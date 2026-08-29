import random
from schemas.image_schemas import GeneratedImageMetadata, ImagePromptRequest

class AIImageGeneratorAgent:
    """
    AI Agent for prompt engineering, style enhancement, and image generation metadata processing.
    """
    def generate_image(self, req: ImagePromptRequest) -> GeneratedImageMetadata:
        style_modifiers = {
            "photorealistic": "hyper-realistic, 8k resolution, cinematic lighting, photorealistic detail",
            "cyberpunk": "neon lighting, futuristic cityscape, cyberpunk aesthetic, octane render",
            "anime": "vibrant anime style, detailed linework, studio ghibli inspired",
            "3d_render": "3D isometric render, blender 3d, soft studio lighting"
        }

        modifier = style_modifiers.get(req.style, "high quality, detailed rendering")
        enhanced = f"{req.user_prompt.strip()}, {modifier}, aspect ratio {req.aspect_ratio}"

        seed = random.randint(100000, 999999)
        mock_url = f"https://api.imagegen.ai/v1/render?seed={seed}&aspect={req.aspect_ratio.replace(':', 'x')}"

        return GeneratedImageMetadata(
            prompt_used=req.user_prompt,
            enhanced_prompt=enhanced,
            style=req.style,
            aspect_ratio=req.aspect_ratio,
            mock_image_url=mock_url,
            seed=seed
        )
