import json
import asyncio
from openai import AsyncOpenAI
from app.providers.llm.base import ScriptProvider, ScriptInput, ScriptOutput, SceneData
from app.core.config import settings


SCRIPT_SYSTEM_PROMPT = """You are an expert short-form video scriptwriter specializing in viral content for social media.
You create highly engaging, conversion-focused scripts for platforms like TikTok, Instagram Reels, and YouTube Shorts.
Your scripts are designed to hook viewers in the first 2 seconds, deliver value fast, and drive action.
Always write in the specified tone and for the specified audience.
Return ONLY valid JSON, no other text."""

SCRIPT_USER_PROMPT = """Create a complete viral short-form video script for the following:

Topic: {topic}
Target Audience: {target_audience}
Tone: {tone}
Niche: {niche}
Duration: {duration}
Platform: {platform}
Visual Style: {visual_style}
Voice Style: {voice_style}
Call-to-Action: {cta}

Return a JSON object with this exact structure:
{{
  "title_hook": "Attention-grabbing opening hook (max 15 words)",
  "full_script": "Complete script with scene markers",
  "voiceover_text": "Clean voiceover narration (no scene markers)",
  "subtitle_text": "On-screen subtitle text",
  "cta_line": "Final call-to-action line",
  "scenes": [
    {{
      "order_index": 0,
      "narration_line": "What the narrator says",
      "on_screen_text": "Short bold text shown on screen",
      "visual_prompt": "Detailed image generation prompt for this scene",
      "estimated_duration": 3.0,
      "transition_type": "cut|fade|slide|zoom"
    }}
  ]
}}

Make it viral, make it punchy, and make every word count for {platform}."""


class OpenAIScriptProvider(ScriptProvider):
    """OpenAI-powered script generation provider."""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL

    @property
    def provider_name(self) -> str:
        return "openai"

    async def generate_script(self, input_data: ScriptInput) -> ScriptOutput:
        prompt = SCRIPT_USER_PROMPT.format(
            topic=input_data.topic,
            target_audience=input_data.target_audience,
            tone=input_data.tone,
            niche=input_data.niche,
            duration=input_data.duration,
            platform=input_data.platform,
            visual_style=input_data.visual_style,
            voice_style=input_data.voice_style,
            cta=input_data.cta,
        )

        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": SCRIPT_SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            response_format={"type": "json_object"},
            temperature=0.8,
        )

        data = json.loads(response.choices[0].message.content)

        scenes = [
            SceneData(
                order_index=s["order_index"],
                narration_line=s["narration_line"],
                on_screen_text=s["on_screen_text"],
                visual_prompt=s["visual_prompt"],
                estimated_duration=s.get("estimated_duration", 3.0),
                transition_type=s.get("transition_type", "fade"),
            )
            for s in data.get("scenes", [])
        ]

        return ScriptOutput(
            title_hook=data["title_hook"],
            full_script=data["full_script"],
            voiceover_text=data["voiceover_text"],
            subtitle_text=data["subtitle_text"],
            cta_line=data["cta_line"],
            scenes=scenes,
        )
