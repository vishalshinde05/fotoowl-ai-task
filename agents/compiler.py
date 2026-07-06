import os
from state import PipelineState


def compiler(state: PipelineState) -> PipelineState:
    """
    Checks whether Video.tsx was generated successfully.
    """

    print("\n==============================")
    print(" COMPILER")
    print("==============================")

    video_file = os.path.join("remotion", "src", "Video.tsx")

    if os.path.isfile(video_file):

        print("Video.tsx Found")

        state["compile_error"] = None

    else:

        print("Video.tsx Not Found")

        state["compile_error"] = "Video.tsx was not generated."

    return state