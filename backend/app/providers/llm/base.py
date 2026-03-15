from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class SceneData:
    order_index: int
    narration_line: str
    on_screen_text: str
    visual_prompt: str
    estimated_duration: float
    transition_type: str = "fade"


@dataclass
class ScriptInput:
    topic: str
    target_audience: str
    tone: str
    niche: str
    duration: str  # "15s", "30s", "60s"
    platform: str  # "tiktok", "reels", "shorts"
    visual_style: str
    voice_style: str
    cta: str


@dataclass
class ScriptOutput:
    title_hook: str
    full_script: str
    voiceover_text: str
    subtitle_text: str
    cta_line: str
    scenes: List[SceneData]


class ScriptProvider(ABC):
    """Abstract base class for LLM script generation providers."""

    @abstractmethod
    async def generate_script(self, input_data: ScriptInput) -> ScriptOutput:
        """Generate a complete video script from the input parameters."""
        pass

    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass
