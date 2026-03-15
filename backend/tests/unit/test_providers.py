import pytest
import asyncio
import os
import tempfile
from app.providers.llm.mock_provider import MockScriptProvider
from app.providers.llm.base import ScriptInput
from app.providers.voice.mock_provider import MockVoiceProvider
from app.providers.voice.base import VoiceInput
from app.providers.image.mock_provider import MockImageProvider
from app.providers.image.base import ImageInput
from app.providers.subtitle.mock_provider import MockSubtitleProvider
from app.providers.subtitle.base import SubtitleInput


@pytest.mark.asyncio
async def test_mock_script_provider():
    provider = MockScriptProvider()
    assert provider.provider_name == "mock"

    output = await provider.generate_script(ScriptInput(
        topic="How to grow your TikTok",
        target_audience="content creators",
        tone="energetic",
        niche="social media",
        duration="15s",
        platform="tiktok",
        visual_style="modern",
        voice_style="professional",
        cta="Follow for more!",
    ))
    assert output.title_hook
    assert output.full_script
    assert len(output.scenes) >= 3
    assert output.voiceover_text
    assert output.cta_line


@pytest.mark.asyncio
async def test_mock_voice_provider():
    provider = MockVoiceProvider()
    assert provider.provider_name == "mock"

    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, "voice.wav")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        output = await provider.generate_voiceover(
            VoiceInput(text="Hello world, this is a test voiceover."),
            output_path,
        )
        assert os.path.exists(output.audio_path)
        assert output.duration_seconds > 0


@pytest.mark.asyncio
async def test_mock_image_provider():
    provider = MockImageProvider()
    assert provider.provider_name == "mock"

    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, "scene.png")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        output = await provider.generate_image(
            ImageInput(prompt="A beautiful sunset over a luxury home", visual_style="cinematic"),
            output_path,
        )
        assert os.path.exists(output.image_path)
        assert output.width == 1080
        assert output.height == 1920


@pytest.mark.asyncio
async def test_mock_subtitle_provider():
    provider = MockSubtitleProvider()
    assert provider.provider_name == "mock"

    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, "subtitles.srt")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        output = await provider.generate_subtitles(
            SubtitleInput(audio_path="/fake/audio.wav"),
            output_path,
        )
        assert os.path.exists(output.srt_path)
        assert len(output.segments) > 0
