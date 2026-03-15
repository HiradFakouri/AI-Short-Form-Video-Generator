from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List


@dataclass
class SubtitleSegment:
    start: float
    end: float
    text: str


@dataclass
class SubtitleInput:
    audio_path: str
    subtitle_style: str = "bold"


@dataclass
class SubtitleOutput:
    srt_path: str
    segments: List[SubtitleSegment]
    provider: str


class SubtitleProvider(ABC):
    """Abstract base class for subtitle/transcription providers."""

    @abstractmethod
    async def generate_subtitles(self, input_data: SubtitleInput, output_path: str) -> SubtitleOutput:
        pass

    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass
