from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class ImageInput:
    prompt: str
    width: int = 1080
    height: int = 1920  # 9:16 vertical
    visual_style: str = "cinematic"


@dataclass
class ImageOutput:
    image_path: str
    width: int
    height: int
    provider: str


class ImageProvider(ABC):
    """Abstract base class for AI image generation providers."""

    @abstractmethod
    async def generate_image(self, input_data: ImageInput, output_path: str) -> ImageOutput:
        pass

    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass
