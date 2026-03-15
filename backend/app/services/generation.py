import uuid
from sqlalchemy.orm import Session
from app.models.project import Project, ProjectStatus
from app.models.script import Script
from app.models.scene import Scene
from app.models.provider_job import ProviderJob, JobStatus
from app.providers.factory import get_script_provider
from app.providers.llm.base import ScriptInput
from loguru import logger


class GenerationService:
    """Handles AI content generation pipeline."""

    async def generate_content(self, project: Project, db: Session) -> tuple[Script, list[Scene]]:
        """Generate script and scenes for a project."""
        provider = get_script_provider()
        settings_obj = project.settings

        # Create provider job record
        job = ProviderJob(
            project_id=project.id,
            provider_type="llm",
            provider_name=provider.provider_name,
            status=JobStatus.RUNNING,
            input_data={
                "topic": project.topic,
                "platform": settings_obj.platform.value if settings_obj else "tiktok",
            }
        )
        db.add(job)
        db.commit()

        try:
            # Update project status
            project.status = ProjectStatus.GENERATING
            db.commit()

            input_data = ScriptInput(
                topic=project.topic,
                target_audience=settings_obj.target_audience if settings_obj else "general audience",
                tone=settings_obj.tone if settings_obj else "energetic",
                niche=settings_obj.niche if settings_obj else "general",
                duration=settings_obj.duration.value if settings_obj else "15s",
                platform=settings_obj.platform.value if settings_obj else "tiktok",
                visual_style=settings_obj.visual_style if settings_obj else "cinematic",
                voice_style=settings_obj.voice_style if settings_obj else "professional",
                cta=settings_obj.cta if settings_obj else "Follow for more!",
            )

            output = await provider.generate_script(input_data)

            # Save script
            script = Script(
                project_id=project.id,
                title_hook=output.title_hook,
                full_script=output.full_script,
                voiceover_text=output.voiceover_text,
                subtitle_text=output.subtitle_text,
                cta_line=output.cta_line,
            )
            db.add(script)

            # Save scenes (remove old ones first)
            db.query(Scene).filter(Scene.project_id == project.id).delete()

            scenes = []
            for scene_data in output.scenes:
                scene = Scene(
                    project_id=project.id,
                    order_index=scene_data.order_index,
                    narration_line=scene_data.narration_line,
                    on_screen_text=scene_data.on_screen_text,
                    visual_prompt=scene_data.visual_prompt,
                    estimated_duration=scene_data.estimated_duration,
                    transition_type=scene_data.transition_type,
                )
                db.add(scene)
                scenes.append(scene)

            project.status = ProjectStatus.REVIEW
            job.status = JobStatus.SUCCESS
            job.output_data = {"script_id": str(script.id), "scene_count": len(scenes)}
            db.commit()
            db.refresh(script)
            for s in scenes:
                db.refresh(s)

            logger.info(f"Generated content for project {project.id} using {provider.provider_name}")
            return script, scenes

        except Exception as e:
            project.status = ProjectStatus.FAILED
            job.status = JobStatus.FAILED
            job.error = str(e)
            db.commit()
            logger.error(f"Generation failed for project {project.id}: {e}")
            raise
