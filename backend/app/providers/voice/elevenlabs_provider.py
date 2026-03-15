import asyncio
import httpx
import os
from app.providers.voice.base import VoiceProvider, VoiceInput, VoiceOutput
from app.core.config import settings

VOICE_STYLE_MAP = {
    "professional": "21m00Tcm4TlvDq8ikWAM",  # Rachel
    "energetic": "AZnzlk1XvdvUeBnXmlld",      # Domi
    "friendly": "EXAVITQu4vr4xnSDxMaL",        # Bella
    "authoritative": "VR6AewLTigWG4xSOukaG",   # Arnold
    "casual": "pNInz6obpgDQGcFmaJgB",           # Adam
}


class ElevenLabsVoiceProvider(VoiceProvider):
    """ElevenLabs text-to-speech provider."""

    @property
    def provider_name(self) -> str:
        return "elevenlabs"

    async def generate_voiceover(self, input_data: VoiceInput, output_path: str) -> VoiceOutput:
        voice_id = input_data.voice_id or VOICE_STYLE_MAP.get(
            input_data.voice_style, settings.ELEVENLABS_DEFAULT_VOICE_ID
        )

        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
        headers = {
            "xi-api-key": settings.ELEVENLABS_API_KEY,
            "Content-Type": "application/json",
        }
        payload = {
            "text": input_data.text,
            "model_id": "eleven_monolingual_v1",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
        }

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "wb") as f:
            f.write(response.content)

        word_count = len(input_data.text.split())
        duration = max(1.0, (word_count / 150) * 60)

        return VoiceOutput(
            audio_path=output_path,
            duration_seconds=duration,
            provider=self.provider_name,
        )
