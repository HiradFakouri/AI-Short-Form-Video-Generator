import asyncio
from typing import List
from app.providers.llm.base import ScriptProvider, ScriptInput, ScriptOutput, SceneData


MOCK_SCRIPTS = {
    "default": {
        "hook": "You won't believe what {topic} can do for you in 2024!",
        "scenes": [
            ("Hook the viewer with a bold statement about {topic}", "Did you know...", "Bold text on dark background, neon glow effect"),
            ("Introduce the problem your audience faces", "The problem is real.", "Person looking frustrated, cinematic close-up"),
            ("Present the solution related to {topic}", "Here's the fix.", "Before/after split screen, bright lighting"),
            ("Show the benefit and social proof", "Results speak!", "Success metrics, upbeat energy"),
            ("Drive the CTA with urgency", "{cta}", "Bold CTA text, arrow pointing down"),
        ]
    }
}


class MockScriptProvider(ScriptProvider):
    """Mock LLM provider - returns realistic dummy content. Used when no API key is configured."""

    @property
    def provider_name(self) -> str:
        return "mock"

    async def generate_script(self, input_data: ScriptInput) -> ScriptOutput:
        await asyncio.sleep(0.5)  # Simulate API latency

        duration_map = {"15s": 3, "30s": 5, "60s": 8}
        scene_count = duration_map.get(input_data.duration, 3)
        scene_duration = float(input_data.duration.replace("s", "")) / scene_count

        hook = f"🔥 {input_data.tone.capitalize()} take on {input_data.topic} for {input_data.target_audience}!"

        scenes_data = [
            SceneData(
                order_index=0,
                narration_line=f"If you're a {input_data.target_audience} who wants to level up with {input_data.topic}...",
                on_screen_text=f"STOP SCROLLING",
                visual_prompt=f"Eye-catching intro card, {input_data.visual_style} style, dark dramatic lighting, text overlay",
                estimated_duration=scene_duration,
                transition_type="cut",
            ),
            SceneData(
                order_index=1,
                narration_line=f"Most people struggle with {input_data.topic} because they don't know this one thing.",
                on_screen_text=f"The #{input_data.niche} secret",
                visual_prompt=f"Person looking confused, {input_data.visual_style} style, {input_data.niche} setting",
                estimated_duration=scene_duration,
                transition_type="fade",
            ),
            SceneData(
                order_index=2,
                narration_line=f"Here's exactly how to make {input_data.topic} work for your {input_data.niche} in {input_data.duration}.",
                on_screen_text="Here's how →",
                visual_prompt=f"Step-by-step visual, {input_data.visual_style} aesthetic, clean and modern",
                estimated_duration=scene_duration,
                transition_type="slide",
            ),
        ]

        if scene_count >= 5:
            scenes_data.extend([
                SceneData(
                    order_index=3,
                    narration_line=f"The results speak for themselves. Real {input_data.target_audience} seeing real results.",
                    on_screen_text="Real results. Real people.",
                    visual_prompt=f"Testimonial-style visual, bright and optimistic, {input_data.visual_style}",
                    estimated_duration=scene_duration,
                    transition_type="fade",
                ),
                SceneData(
                    order_index=4,
                    narration_line=f"{input_data.cta} Don't miss out — this is for serious {input_data.target_audience} only.",
                    on_screen_text=input_data.cta,
                    visual_prompt=f"Bold CTA card, {input_data.platform}-optimized vertical format, {input_data.visual_style}",
                    estimated_duration=scene_duration,
                    transition_type="cut",
                ),
            ])

        if scene_count >= 8:
            for i in range(5, 8):
                scenes_data.append(SceneData(
                    order_index=i,
                    narration_line=f"Point {i - 4}: Another key insight about {input_data.topic} for {input_data.target_audience}.",
                    on_screen_text=f"Tip #{i - 4}",
                    visual_prompt=f"Info card, {input_data.visual_style} style, informative layout",
                    estimated_duration=scene_duration,
                    transition_type="fade",
                ))

        full_script = "\n\n".join([
            f"[SCENE {s.order_index + 1}]\n{s.narration_line}" for s in scenes_data
        ])

        voiceover_text = " ".join([s.narration_line for s in scenes_data])
        subtitle_text = " | ".join([s.on_screen_text for s in scenes_data])

        return ScriptOutput(
            title_hook=hook,
            full_script=full_script,
            voiceover_text=voiceover_text,
            subtitle_text=subtitle_text,
            cta_line=input_data.cta,
            scenes=scenes_data,
        )
