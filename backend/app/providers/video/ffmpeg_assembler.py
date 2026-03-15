import asyncio
import os
import subprocess
import shutil
from app.providers.video.base import VideoAssembler, VideoAssemblyInput, VideoAssemblyOutput
from app.core.config import settings
from loguru import logger


class FFmpegVideoAssembler(VideoAssembler):
    """FFmpeg-based local video assembler. Handles the full render pipeline."""

    @property
    def provider_name(self) -> str:
        return "ffmpeg"

    async def assemble(self, input_data: VideoAssemblyInput, output_path: str) -> VideoAssemblyOutput:
        if not shutil.which(settings.FFMPEG_PATH):
            logger.warning("ffmpeg not found, creating placeholder video")
            return await self._create_placeholder(input_data, output_path)

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        # Build individual scene clips
        scene_clips = []
        for i, scene in enumerate(input_data.scenes):
            clip_path = output_path.replace(".mp4", f"_scene_{i}.mp4")
            await self._make_scene_clip(scene, clip_path, input_data.width, input_data.height, input_data.fps)
            scene_clips.append(clip_path)

        # Concatenate all scene clips
        concat_path = output_path.replace(".mp4", "_concat.mp4")
        await self._concat_clips(scene_clips, concat_path)

        # Burn subtitles if available
        if input_data.subtitle_srt_path and os.path.exists(input_data.subtitle_srt_path):
            subtitled_path = output_path.replace(".mp4", "_subtitled.mp4")
            await self._burn_subtitles(concat_path, input_data.subtitle_srt_path, subtitled_path)
            os.rename(subtitled_path, output_path)
            os.remove(concat_path)
        else:
            os.rename(concat_path, output_path)

        # Cleanup scene clips
        for clip in scene_clips:
            if os.path.exists(clip):
                os.remove(clip)

        file_size = os.path.getsize(output_path)
        total_duration = sum(s.duration for s in input_data.scenes)

        return VideoAssemblyOutput(
            video_path=output_path,
            duration_seconds=total_duration,
            file_size_bytes=file_size,
            provider=self.provider_name,
        )

    async def _make_scene_clip(self, scene, output: str, width: int, height: int, fps: int):
        """Create a video clip from an image + optional audio."""
        img = scene.image_path if os.path.exists(scene.image_path) else self._placeholder_img(width, height, output)

        if scene.audio_path and os.path.exists(scene.audio_path):
            cmd = [
                settings.FFMPEG_PATH, "-y",
                "-loop", "1", "-i", img,
                "-i", scene.audio_path,
                "-c:v", "libx264", "-tune", "stillimage",
                "-c:a", "aac", "-b:a", "128k",
                "-pix_fmt", "yuv420p",
                "-t", str(scene.duration),
                "-vf", f"scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2",
                output
            ]
        else:
            cmd = [
                settings.FFMPEG_PATH, "-y",
                "-loop", "1", "-i", img,
                "-c:v", "libx264", "-tune", "stillimage",
                "-pix_fmt", "yuv420p",
                "-t", str(scene.duration),
                "-vf", f"scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2",
                "-an", output
            ]

        proc = await asyncio.create_subprocess_exec(
            *cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        _, stderr = await proc.communicate()
        if proc.returncode != 0:
            logger.error(f"FFmpeg scene error: {stderr.decode()}")

    async def _concat_clips(self, clips: list, output: str):
        """Concatenate multiple video clips."""
        list_file = output + ".txt"
        with open(list_file, "w") as f:
            for clip in clips:
                f.write(f"file '{os.path.abspath(clip)}'\n")

        cmd = [
            settings.FFMPEG_PATH, "-y",
            "-f", "concat", "-safe", "0", "-i", list_file,
            "-c", "copy", output
        ]
        proc = await asyncio.create_subprocess_exec(
            *cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        await proc.communicate()
        os.remove(list_file)

    async def _burn_subtitles(self, video_path: str, srt_path: str, output: str):
        """Burn SRT subtitles onto video."""
        cmd = [
            settings.FFMPEG_PATH, "-y",
            "-i", video_path,
            "-vf", f"subtitles={srt_path}:force_style='FontSize=24,Alignment=2,MarginV=50,Bold=1,PrimaryColour=&HFFFFFF&'",
            "-c:a", "copy",
            output
        ]
        proc = await asyncio.create_subprocess_exec(
            *cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        _, stderr = await proc.communicate()
        if proc.returncode != 0:
            logger.warning(f"Subtitle burn failed, using video without subtitles: {stderr.decode()[:200]}")
            import shutil as sh
            sh.copy(video_path, output)

    async def _create_placeholder(self, input_data: VideoAssemblyInput, output_path: str) -> VideoAssemblyOutput:
        """Create a minimal placeholder when ffmpeg is unavailable."""
        # Create a simple text file as placeholder
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        placeholder = output_path.replace(".mp4", "_placeholder.txt")
        with open(placeholder, "w") as f:
            f.write(f"PLACEHOLDER: Video would be {sum(s.duration for s in input_data.scenes):.1f}s long\n")
            f.write(f"Scenes: {len(input_data.scenes)}\n")
            f.write("Install ffmpeg to generate real videos.\n")

        return VideoAssemblyOutput(
            video_path=placeholder,
            duration_seconds=sum(s.duration for s in input_data.scenes),
            file_size_bytes=os.path.getsize(placeholder),
            provider="placeholder",
        )

    def _placeholder_img(self, width: int, height: int, output_path: str) -> str:
        """Create a black placeholder image."""
        from PIL import Image
        img = Image.new("RGB", (width, height), color=(10, 10, 20))
        path = output_path + "_placeholder.png"
        img.save(path)
        return path
