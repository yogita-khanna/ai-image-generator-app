import pytest
from core.image_agent import AIImageGeneratorAgent
from schemas.image_schemas import ImagePromptRequest

def test_image_prompt_enhancement():
    agent = AIImageGeneratorAgent()
    req = ImagePromptRequest(user_prompt="Futuristic city sunset", style="cyberpunk", aspect_ratio="16:9")
    metadata = agent.generate_image(req)

    assert "neon lighting" in metadata.enhanced_prompt
    assert metadata.style == "cyberpunk"
    assert metadata.seed > 0
