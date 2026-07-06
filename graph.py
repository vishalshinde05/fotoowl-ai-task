from langgraph.graph import StateGraph

from state import PipelineState
from agents.image_analyzer import image_analyzer
from agents.prompt_parser import prompt_parser
from agents.storyboard_writer import storyboard_writer
from agents.script_generator import script_generator
from agents.compiler import compiler
from agents.renderer import renderer

builder = StateGraph(PipelineState)

builder.add_node("image_analyzer", image_analyzer)
builder.add_node("prompt_parser", prompt_parser)
builder.add_node("storyboard_writer", storyboard_writer)
builder.add_node("script_generator", script_generator)
builder.add_node("compiler", compiler)
builder.add_node("renderer", renderer)

builder.set_entry_point("image_analyzer")

builder.add_edge("image_analyzer", "prompt_parser")
builder.add_edge("image_analyzer", "prompt_parser")
builder.add_edge("prompt_parser", "storyboard_writer")
builder.add_edge("storyboard_writer", "script_generator")
builder.add_edge("script_generator", "compiler")
builder.add_edge("renderer", "__end__")


builder.set_finish_point("prompt_parser")
builder.set_finish_point("storyboard_writer")
builder.set_finish_point("script_generator")


graph = builder.compile()
def compiler_router(state):

    if state["compile_error"] == "":
        return "success"

    if state["retry_count"] >= 3:
        return "success"

    return "retry"
builder.add_conditional_edges(
    "compiler",
    compiler_router,
    {
        "success": "renderer",
        "retry": "script_generator"
    }
)
graph = builder.compile()