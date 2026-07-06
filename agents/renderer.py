import os
import subprocess

from state import PipelineState


def renderer(state: PipelineState) -> PipelineState:
    """
    Render the final video using Remotion.
    """

    print("\n==============================")
    print(" RENDERER")
    print("==============================")

    if state.get("compile_error"):
        print("Compilation failed. Rendering skipped.")
        state["output_video"] = ""
        return state

    os.makedirs("output", exist_ok=True)

    output_video = os.path.join("output", "final_video.mp4")

    command = (
        "npx remotion render "
        "src/index.ts "
        "MyVideo "
        "../output/final_video.mp4"
    )

    try:
        subprocess.run(
            command,
            cwd="remotion",
            shell=True,      
            check=True
        )

        print("\nVideo Rendered Successfully")

        state["output_video"] = output_video

    except subprocess.CalledProcessError as e:

        print("\nRendering Failed")
        print(e)

        state["output_video"] = ""

    return state