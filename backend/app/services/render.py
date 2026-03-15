import os
import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from app.models.project import Project, ProjectStatus
from app.models.scene import Scene
from app.models.script import Script
from app.models.render import Render, RenderStatus
from app.models.asset import Asset, AssetType
from app.providers.factory import get_image_provider, get_voice_provider, get_subtitle_provider, get_video_assembler
from app.providers.image.base import ImageInput
from app.providers.voice.base import VoiceInput
from app.providers.subtitle.base import SubtitleInput
from app.providers.video.base import VideoAssemblyInput, SceneAsset
from app.services.storage import storage_service, generate_asset_filename
from loguru import logger


class RenderService:
    """Handles the full video render pipeline."""

    async def render_project(self, project: Project, render: Render, db: Session):
        """Execute the full render pipeline for a project."""
        try:
            render.status = RenderStatus.PROCESSING
            render.started_at = datetime.utcnow()
            render.progress = 5.0
            db.commit()

            scenes = db.query(Scene).filter(Scene.project_id == project.id).order_by(Scene.order_index).all()
            script = db.query(Script).filter(Script.project_id == project.id).first()

            if not scenes:
                raise ValueError("No scenes found for this project")

            # Step 1: Generate images (20%)
            render.progress = 10.0
            db.commit()
            image_provider = get_image_provider()
            scene_images = []

            for i, scene in enumerate(scenes):
                img_filename = generate_asset_filename(f"scene_{i}", "png")
                img_path = storage_service.get_path(f"projects/{project.id}/images", img_filename)

                img_out = await image_provider.generate_image(
                    ImageInput(
                        prompt=scene.visual_prompt or f"Scene {i+1}: {scene.on_screen_text}",
                        visual_style=project.settings.visual_style if project.settings else "cinematic",
                    ),
                    img_path,
                )
                scene_images.append(img_out.image_path)

                asset = Asset(
                    project_id=project.id,
                    asset_type=AssetType.IMAGE,
                    filename=img_filename,
                    storage_path=img_out.image_path,
                    public_url=storage_service.get_url(img_out.image_path),
                    mime_type="image/png",
                    provider=image_provider.provider_name,
                )
                db.add(asset)
                scene.image_asset_id = None  # Will set after flush
                db.flush()
                scene.image_asset_id = asset.id

                render.progress = 10.0 + (i + 1) / len(scenes) * 30.0
                db.commit()

            # Step 2: Generate voiceover (50%)
            voice_provider = get_voice_provider()
            voiceover_path = None

            if script and script.voiceover_text:
                vo_filename = generate_asset_filename("voiceover", "wav")
                vo_path = storage_service.get_path(f"projects/{project.id}/audio", vo_filename)

                vo_out = await voice_provider.generate_voiceover(
                    VoiceInput(
                        text=script.voiceover_text,
                        voice_style=project.settings.voice_style if project.settings else "professional",
                    ),
                    vo_path,
                )
                voiceover_path = vo_out.audio_path

                asset = Asset(
                    project_id=project.id,
                    asset_type=AssetType.AUDIO,
                    filename=vo_filename,
                    storage_path=vo_path,
                    public_url=storage_service.get_url(vo_path),
                    mime_type="audio/wav",
                    provider=voice_provider.provider_name,
                )
                db.add(asset)
                db.commit()

            render.progress = 55.0
            db.commit()

            # Step 3: Generate subtitles (60%)
            subtitle_provider = get_subtitle_provider()
            srt_path = None

            if voiceover_path:
                srt_filename = generate_asset_filename("subtitles", "srt")
                srt_out_path = storage_service.get_path(f"projects/{project.id}/subtitles", srt_filename)

                sub_out = await subtitle_provider.generate_subtitles(
                    SubtitleInput(
                        audio_path=voiceover_path,
                        subtitle_style=project.settings.subtitle_style if project.settings else "bold",
                    ),
                    srt_out_path,
                )
                srt_path = sub_out.srt_path

                asset = Asset(
                    project_id=project.id,
                    asset_type=AssetType.SUBTITLE,
                    filename=srt_filename,
                    storage_path=srt_out_path,
                    public_url=storage_service.get_url(srt_out_path),
                    mime_type="text/plain",
                    provider=subtitle_provider.provider_name,
                )
                db.add(asset)
                db.commit()

            render.progress = 65.0
            db.commit()

            # Step 4: Assemble video (90%)
            assembler = get_video_assembler()

            scene_assets = []
            for i, scene in enumerate(scenes):
                scene_assets.append(SceneAsset(
                    image_path=scene_images[i],
                    audio_path=voiceover_path if i == 0 else None,
                    duration=scene.estimated_duration,
                    transition=scene.transition_type,
                    subtitle_text=scene.on_screen_text,
                ))

            out_filename = generate_asset_filename(f"project_{project.id}", "mp4")
            out_path = storage_service.get_path(f"projects/{project.id}/renders", out_filename)

            assembly_out = await assembler.assemble(
                VideoAssemblyInput(
                    scenes=scene_assets,
                    subtitle_srt_path=srt_path,
                    background_audio_path=None,
                ),
                out_path,
            )

            render.progress = 95.0
            db.commit()

            # Save final video asset
            video_asset = Asset(
                project_id=project.id,
                asset_type=AssetType.VIDEO,
                filename=out_filename,
                storage_path=assembly_out.video_path,
                public_url=storage_service.get_url(assembly_out.video_path),
                file_size=assembly_out.file_size_bytes,
                mime_type="video/mp4",
                provider=assembler.provider_name,
            )
            db.add(video_asset)

            render.status = RenderStatus.COMPLETE
            render.output_path = assembly_out.video_path
            render.output_url = storage_service.get_url(assembly_out.video_path)
            render.duration_seconds = assembly_out.duration_seconds
            render.file_size = f"{assembly_out.file_size_bytes / 1024 / 1024:.2f} MB"
            render.progress = 100.0
            render.completed_at = datetime.utcnow()

            project.status = ProjectStatus.COMPLETE
            db.commit()

            logger.info(f"Render complete for project {project.id}: {assembly_out.video_path}")

        except Exception as e:
            render.status = RenderStatus.FAILED
            render.error_message = str(e)
            render.completed_at = datetime.utcnow()
            project.status = ProjectStatus.FAILED
            db.commit()
            logger.error(f"Render failed for project {project.id}: {e}")
            raise
