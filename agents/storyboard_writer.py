import json

from google.genai import types

from agents.gemini_client import client
from state import PipelineState


def storyboard_writer(state: PipelineState) -> PipelineState:
    """
    Generate an AI storyboard using Gemini.
    """

    print("\n==============================")
    print(" STORYBOARD WRITER (Gemini)")
    print("==============================")

    image_analysis = state.get("image_analysis", [])
    video_intent = state.get("video_intent", {})

    if not image_analysis:
        print("No image analysis found.")
        state["storyboard"] = []
        return state

    prompt = f"""
You are an expert cinematic storyboard planner.

Video Style:
{video_intent.get("style", "cinematic")}

Transition:
{video_intent.get("transition", "fade")}

Images:
{json.dumps(image_analysis, indent=2)}

For EACH image generate ONE scene.

Return ONLY valid JSON.

Format:

[
  {{
    "scene":1,
    "image":"image.jpg",
    "description":"...",
    "duration":180,
    "transition":"fade",
    "camera_motion":"zoom_in",
    "animation":"zoom",
    "emotion":"peaceful",
    "style":"cinematic"
  }}
]

Rules:

camera_motion MUST be one of:
zoom_in
zoom_out
pan_left
pan_right
none

transition MUST be one of:
fade
crossfade
slide

animation MUST be one of:
zoom
scale
none

emotion MUST be one of:
peaceful
energetic
dramatic
neutral

Return ONLY JSON.
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.3
            )
        )

        text = response.text.strip()

        if text.startswith("```"):
            text = text.replace("```json", "")
            text = text.replace("```", "")
            text = text.strip()

        storyboard = json.loads(text)

        state["storyboard"] = storyboard

        print("\nStoryboard Generated Successfully\n")

        for scene in storyboard:
            print(scene)

    except Exception as e:

        print("Gemini storyboard generation failed.")
        print(e)

        storyboard = []

        for i, image in enumerate(image_analysis):

            storyboard.append({
                "scene": i + 1,
                "image": image["image"],
                "description": image["description"],
                "duration": 180,
                "transition": "fade",
                "camera_motion": "zoom_in",
                "animation": "zoom",
                "emotion": "neutral",
                "style": video_intent.get("style", "cinematic")
            })

        state["storyboard"] = storyboard

    return state