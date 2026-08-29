from typing import List, Optional
from pydantic import BaseModel, Field

class ImagePromptRequest(BaseModel):
    user_prompt: str = Field(min_length=5)
    style: str = "photorealistic"  # photorealistic, anime, cyberpunk, 3d_render
    aspect_ratio: str = "16:9"     # 1:1, 16:9, 9:16

class GeneratedImageMetadata(BaseModel):
    prompt_used: str
    enhanced_prompt: str
    style: str
    aspect_ratio: str
    mock_image_url: str
    seed: int
