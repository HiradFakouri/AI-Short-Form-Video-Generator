import asyncio
import os
import struct
import wave
from app.providers.voice.base import VoiceProvider, VoiceInput, VoiceOutput


def _create_silent_wav(path: str, duration_seconds: float = 3.0, sample_rate: int = 44100):
    """Create a silent WAV file of given duration."""
    num_samples = int(sample_rate * duration_seconds)
    with wave.open(path, 'w') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(sample_rate)
        f.writeframes(b'\x00\x00' * num_samples)


class MockVoiceProvider(VoiceProvider):
    """Mock voice provider - creates silent audio files. Used when no API key is configured."""

    @property
    def provider_name(self) -> str:
        return "mock"

    async def generate_voiceover(self, input_data: VoiceInput, output_path: str) -> VoiceOutput:
        await asyncio.sleep(0.3)

        # Estimate duration based on word count (average 150 words/minute)
        word_count = len(input_data.text.split())
        duration = max(1.0, (word_count / 150) * 60)

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        _create_silent_wav(output_path, duration)

        return VoiceOutput(
            audio_path=output_path,
            duration_seconds=duration,
            provider=self.provider_name,
        )
