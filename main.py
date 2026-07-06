import os

from langgraph.graph import StateGraph, END

from state import PipelineState

from agents.image_analyzer import image_analyzer
from agents.prompt_parser import prompt_parser
from agents.storyboard_writer import storyboard_writer
from agents.script_generator import script_generator
from agents.compiler import compiler
from agents.renderer import renderer



IMAGE_FOLDER = "images"

if not os.path.exists(IMAGE_FOLDER):
    raise FileNotFoundError(f"Folder '{IMAGE_FOLDER}' does not exist.")

images = []

for file in sorted(os.listdir(IMAGE_FOLDER)):
    if file.lower().endswith((".jpg", ".jpeg", ".png")):
        images.append(os.path.join(IMAGE_FOLDER, file))

if not images:
    raise ValueError("No JPG, JPEG, or PNG images found in the 'images' folder.")

print("\nImages Found:")
for image in images:
    print(image)



state = {
    "user_prompt": "Create a cinematic slideshow with smooth transitions.",
    "images": images,
    "image_analysis": [],
    "video_intent": {},
    "storyboard": [],
    "remotion_script": "",
    "compile_error": None,
    "retry_count": 0,
    "output_video": ""
}



builder = StateGraph(PipelineState)

builder.add_node("image_analyzer", image_analyzer)
builder.add_node("prompt_parser", prompt_parser)
builder.add_node("storyboard_writer", storyboard_writer)
builder.add_node("script_generator", script_generator)
builder.add_node("compiler", compiler)
builder.add_node("renderer", renderer)



builder.set_entry_point("image_analyzer")

builder.add_edge("image_analyzer", "prompt_parser")
builder.add_edge("prompt_parser", "storyboard_writer")
builder.add_edge("storyboard_writer", "script_generator")
builder.add_edge("script_generator", "compiler")
builder.add_edge("compiler", "renderer")
builder.add_edge("renderer", END)



graph = builder.compile()



result = graph.invoke(state)



print("\n==============================")
print(" Video Generation Completed ")
print("==============================")

print(result)