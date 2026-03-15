import asyncio
import httpx
import os
import base64
from openai import AsyncOpenAI
from app.providers.image.base import ImageProvider, ImageInput, ImageOutput
from app.core.config import settings


class OpenAIImageProvider(ImageProvider):
    """OpenAI DALL-E image generation provider."""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

    @property
    def provider_name(self) -> str:
        return "openai_dalle"

    async def generate_image(self, input_data: ImageInput, output_path: str) -> ImageOutput:
        enhanced_prompt = (
            f"{input_data.prompt}. "
            f"Style: {input_data.visual_style}. "
            f"Vertical 9:16 format, social media short-form video scene. "
            f"High quality, professional, visually striking."
        )

        response = await self.client.images.generate(
            model="dall-e-3",
            prompt=enhanced_prompt[:4000],
            size="1024x1792",
            quality="standard",
            n=1,
            response_format="b64_json",
        )

        image_data = base64.b64decode(response.data[0].b64_json)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "wb") as f:
            f.write(image_data)

        return ImageOutput(
            image_path=output_path,
            width=1024,
            height=1792,
            provider=self.provider_name,
        )
