from app.core.config import settings
from app.providers.llm.base import ScriptProvider
from app.providers.voice.base import VoiceProvider
from app.providers.subtitle.base import SubtitleProvider
from app.providers.image.base import ImageProvider
from app.providers.video.base import VideoAssembler


def get_script_provider() -> ScriptProvider:
    if settings.LLM_PROVIDER == "openai" and settings.OPENAI_API_KEY:
        from app.providers.llm.openai_provider import OpenAIScriptProvider
        return OpenAIScriptProvider()
    from app.providers.llm.mock_provider import MockScriptProvider
    return MockScriptProvider()


def get_voice_provider() -> VoiceProvider:
    if settings.VOICE_PROVIDER == "elevenlabs" and settings.ELEVENLABS_API_KEY:
        from app.providers.voice.elevenlabs_provider import ElevenLabsVoiceProvider
        return ElevenLabsVoiceProvider()
    from app.providers.voice.mock_provider import MockVoiceProvider
    return MockVoiceProvider()


def get_subtitle_provider() -> SubtitleProvider:
    from app.providers.subtitle.mock_provider import MockSubtitleProvider
    return MockSubtitleProvider()


def get_image_provider() -> ImageProvider:
    if settings.IMAGE_PROVIDER == "openai" and settings.OPENAI_API_KEY:
        from app.providers.image.openai_provider import OpenAIImageProvider
        return OpenAIImageProvider()
    from app.providers.image.mock_provider import MockImageProvider
    return MockImageProvider()


def get_video_assembler() -> VideoAssembler:
    from app.providers.video.ffmpeg_assembler import FFmpegVideoAssembler
    return FFmpegVideoAssembler()
