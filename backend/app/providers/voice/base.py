from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class VoiceInput:
    text: str
    voice_style: str = "professional"
    voice_id: Optional[str] = None
    speed: float = 1.0


@dataclass
class VoiceOutput:
    audio_path: str
    duration_seconds: float
    provider: str


class VoiceProvider(ABC):
    """Abstract base class for text-to-speech voice providers."""

    @abstractmethod
    async def generate_voiceover(self, input_data: VoiceInput, output_path: str) -> VoiceOutput:
        """Generate audio from text and save to output_path."""
        pass

    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass
