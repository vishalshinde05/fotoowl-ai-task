import os
from PIL import Image

from state import PipelineState
from agents.gemini_client import client


def analyze_image(image_path: str) -> str:
    """
    Analyze an image using Gemini Vision.
    """

    try:
        image = Image.open(image_path)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                "Analyze this image for a video generation pipeline. "
                "Describe the scene, important objects, mood, lighting, and camera perspective in 2-3 sentences.",
                image,
            ],
        )

        return response.text.strip()

    except Exception as e:
        return f"Image analysis failed: {e}"


def image_analyzer(state: PipelineState) -> PipelineState:
    """
    Analyze all images using Gemini Vision.
    """

    print("\n==============================")
    print(" IMAGE ANALYZER (Gemini Vision)")
    print("==============================")

    images = state.get("images", [])

    if not images:
        print("No images found.")
        state["image_analysis"] = []
        return state

    analysis = []

    for image_path in images:

        if not os.path.isfile(image_path):
            print(f"Image not found: {image_path}")
            continue

        print(f"\nAnalyzing: {os.path.basename(image_path)}")

        description = analyze_image(image_path)

        print(description)

        analysis.append(
            {
                "image": os.path.basename(image_path),
                "description": description,
            }
        )

    state["image_analysis"] = analysis

    return state