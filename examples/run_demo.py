import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.image_agent import AIImageGeneratorAgent
from schemas.image_schemas import ImagePromptRequest

def main():
    print("==========================================================")
    print("   PROJECT 23 — AI IMAGE GENERATOR APP DEMO ")
    print("==========================================================\n")

    agent = AIImageGeneratorAgent()
    req = ImagePromptRequest(user_prompt="Futuristic workspace with AI holographic screens", style="cyberpunk", aspect_ratio="16:9")

    metadata = agent.generate_image(req)
    print(f"Original Prompt : {metadata.prompt_used}")
    print(f"Enhanced Prompt : {metadata.enhanced_prompt}")
    print(f"Style           : {metadata.style}")
    print(f"Aspect Ratio    : {metadata.aspect_ratio}")
    print(f"Generated URL   : {metadata.mock_image_url}")
    print("----------------------------------------------------------")

if __name__ == "__main__":
    main()
