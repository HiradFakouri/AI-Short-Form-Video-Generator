# Provider Abstractions

All AI providers are behind abstract base classes. The factory module auto-selects real vs mock based on API key presence.

## ScriptProvider (LLM)

```python
class ScriptProvider(ABC):
    async def generate_script(self, input: ScriptInput) -> ScriptOutput: ...

# Implementations:
# - MockScriptProvider  (default, no API key needed)
# - OpenAIScriptProvider (requires OPENAI_API_KEY)

# To add a new provider (e.g., Claude):
class ClaudeScriptProvider(ScriptProvider):
    @property
    def provider_name(self): return "claude"
    async def generate_script(self, input): ...
```

**ScriptInput fields:** topic, target_audience, tone, niche, duration, platform, visual_style, voice_style, cta

**ScriptOutput fields:** title_hook, full_script, voiceover_text, subtitle_text, cta_line, scenes[]

---

## VoiceProvider (TTS)

```python
class VoiceProvider(ABC):
    async def generate_voiceover(self, input: VoiceInput, output_path: str) -> VoiceOutput: ...

# Implementations:
# - MockVoiceProvider    (creates silent WAV)
# - ElevenLabsVoiceProvider (requires ELEVENLABS_API_KEY)
```

---

## ImageProvider

```python
class ImageProvider(ABC):
    async def generate_image(self, input: ImageInput, output_path: str) -> ImageOutput: ...

# Implementations:
# - MockImageProvider       (creates PIL placeholder image, 1080x1920)
# - OpenAIImageProvider     (DALL-E 3, requires OPENAI_API_KEY)
```

---

## SubtitleProvider

```python
class SubtitleProvider(ABC):
    async def generate_subtitles(self, input: SubtitleInput, output_path: str) -> SubtitleOutput: ...

# Implementations:
# - MockSubtitleProvider  (creates placeholder SRT)
# Future: WhisperSubtitleProvider
```

---

## VideoAssembler

```python
class VideoAssembler(ABC):
    async def assemble(self, input: VideoAssemblyInput, output_path: str) -> VideoAssemblyOutput: ...

# Implementations:
# - FFmpegVideoAssembler  (requires ffmpeg in PATH)
# Future: RunwayVideoAssembler, KlingVideoAssembler
```

---

## Adding a New Provider

1. Create `backend/app/providers/{type}/my_provider.py`
2. Extend the base class
3. Add to `backend/app/providers/factory.py`
4. Add config in `backend/.env.example`

## Provider Selection Logic

```python
# factory.py
def get_script_provider():
    if settings.LLM_PROVIDER == "openai" and settings.OPENAI_API_KEY:
        return OpenAIScriptProvider()
    return MockScriptProvider()  # graceful fallback
```

All providers are swappable at runtime via environment variables. No code changes needed.
