from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class SceneAsset:
    image_path: str
    audio_path: Optional[str]
    duration: float
    transition: str = "fade"
    subtitle_text: Optional[str] = None


@dataclass
class VideoAssemblyInput:
    scenes: List[SceneAsset]
    subtitle_srt_path: Optional[str]
    background_audio_path: Optional[str]
    width: int = 1080
    height: int = 1920
    fps: int = 30


@dataclass
class VideoAssemblyOutput:
    video_path: str
    duration_seconds: float
    file_size_bytes: int
    provider: str


class VideoAssembler(ABC):
    """Abstract base class for video assembly providers."""

    @abstractmethod
    async def assemble(self, input_data: VideoAssemblyInput, output_path: str) -> VideoAssemblyOutput:
        pass

    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass
