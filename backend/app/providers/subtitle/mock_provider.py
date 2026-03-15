import asyncio
import os
from app.providers.subtitle.base import SubtitleProvider, SubtitleInput, SubtitleOutput, SubtitleSegment


class MockSubtitleProvider(SubtitleProvider):
    """Mock subtitle provider - generates placeholder SRT file."""

    @property
    def provider_name(self) -> str:
        return "mock"

    async def generate_subtitles(self, input_data: SubtitleInput, output_path: str) -> SubtitleOutput:
        await asyncio.sleep(0.2)

        segments = [
            SubtitleSegment(start=0.0, end=3.0, text="Welcome to this amazing video!"),
            SubtitleSegment(start=3.0, end=6.0, text="Here's what you need to know..."),
            SubtitleSegment(start=6.0, end=9.0, text="This is the key insight for you."),
            SubtitleSegment(start=9.0, end=12.0, text="Follow for more great content!"),
        ]

        srt_content = ""
        for i, seg in enumerate(segments, 1):
            start = _format_srt_time(seg.start)
            end = _format_srt_time(seg.end)
            srt_content += f"{i}\n{start} --> {end}\n{seg.text}\n\n"

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w") as f:
            f.write(srt_content)

        return SubtitleOutput(
            srt_path=output_path,
            segments=segments,
            provider=self.provider_name,
        )


def _format_srt_time(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int((seconds % 1) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
