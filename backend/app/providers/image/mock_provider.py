import asyncio
import os
from PIL import Image, ImageDraw, ImageFont
from app.providers.image.base import ImageProvider, ImageInput, ImageOutput


SCENE_COLORS = [
    (15, 15, 35),    # deep navy
    (25, 10, 40),    # dark purple
    (10, 30, 20),    # dark green
    (35, 15, 5),     # dark amber
    (5, 20, 40),     # deep blue
    (30, 5, 20),     # dark magenta
    (20, 20, 5),     # dark olive
    (5, 35, 35),     # dark teal
]


class MockImageProvider(ImageProvider):
    """Mock image provider - creates styled placeholder images with scene text."""

    @property
    def provider_name(self) -> str:
        return "mock"

    async def generate_image(self, input_data: ImageInput, output_path: str) -> ImageOutput:
        await asyncio.sleep(0.1)

        img = Image.new("RGB", (input_data.width, input_data.height), color=(10, 10, 20))
        draw = ImageDraw.Draw(img)

        # Gradient-like background using lines
        scene_idx = hash(input_data.prompt) % len(SCENE_COLORS)
        base_color = SCENE_COLORS[scene_idx]
        for y in range(input_data.height):
            ratio = y / input_data.height
            r = int(base_color[0] + ratio * 30)
            g = int(base_color[1] + ratio * 20)
            b = int(base_color[2] + ratio * 40)
            draw.line([(0, y), (input_data.width, y)], fill=(min(r, 255), min(g, 255), min(b, 255)))

        # Visual style overlay lines (grid/film grain effect)
        for i in range(0, input_data.width, 80):
            draw.line([(i, 0), (i, input_data.height)], fill=(255, 255, 255, 10), width=1)
        for i in range(0, input_data.height, 80):
            draw.line([(0, i), (input_data.width, i)], fill=(255, 255, 255, 10), width=1)

        # Wrap and draw prompt text in the center
        words = input_data.prompt.split()
        lines = []
        current = []
        for word in words:
            current.append(word)
            if len(" ".join(current)) > 28:
                lines.append(" ".join(current[:-1]))
                current = [word]
        if current:
            lines.append(" ".join(current))

        max_lines = 6
        lines = lines[:max_lines]
        font_size = 42
        line_height = font_size + 12
        total_height = len(lines) * line_height
        start_y = (input_data.height - total_height) // 2

        # White semi-transparent box behind text
        padding = 30
        draw.rectangle(
            [60, start_y - padding, input_data.width - 60, start_y + total_height + padding],
            fill=(0, 0, 0, 120)
        )

        for i, line in enumerate(lines):
            text_width = len(line) * (font_size // 2)
            x = (input_data.width - text_width) // 2
            y = start_y + i * line_height
            draw.text((x + 2, y + 2), line, fill=(0, 0, 0, 128))  # shadow
            draw.text((x, y), line, fill=(255, 255, 255))

        # Style badge at top
        style_text = f"[{input_data.visual_style.upper()}]"
        draw.text((30, 40), style_text, fill=(200, 200, 200))

        # 9:16 ratio indicator at bottom
        draw.text((30, input_data.height - 50), "9:16 • MOCK RENDER", fill=(150, 150, 150))

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        img.save(output_path, "PNG")

        return ImageOutput(
            image_path=output_path,
            width=input_data.width,
            height=input_data.height,
            provider=self.provider_name,
        )
