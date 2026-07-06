import os
from state import PipelineState




def get_animation_values(scene: dict):
    """
    Convert AI storyboard decisions into animation parameters.
    """

    camera = scene.get("camera_motion", "zoom_in")
    animation = scene.get("animation", "zoom")
    emotion = scene.get("emotion", "neutral")
    transition = scene.get("transition", "fade")

    values = {
        "startScale": 1.0,
        "endScale": 1.0,
        "startX": 0,
        "endX": 0,
        "fadeFrames": 20
    }

    # Camera movement
    if camera == "zoom_in":
        values["endScale"] = 1.15

    elif camera == "zoom_out":
        values["startScale"] = 1.15

    elif camera == "pan_left":
        values["startX"] = 80

    elif camera == "pan_right":
        values["startX"] = -80

    # Animation style
    if animation == "zoom":
        values["endScale"] += 0.05

    elif animation == "scale":
        values["endScale"] += 0.03

    # Emotion
    if emotion == "peaceful":
        values["endScale"] += 0.02

    elif emotion == "energetic":
        values["endScale"] += 0.08

    # Transition
    if transition == "crossfade":
        values["fadeFrames"] = 35

    elif transition == "slide":
        values["fadeFrames"] = 10

    else:
        values["fadeFrames"] = 20

    return values




def generate_header():

    return """import React from "react";
import {
    AbsoluteFill,
    Img,
    Sequence,
    interpolate,
    staticFile,
    useCurrentFrame,
} from "remotion";

const AnimatedImage = ({
    src,
    startScale,
    endScale,
    startX,
    endX,
    fadeFrames,
    duration,
}: {
    src: string;
    startScale: number;
    endScale: number;
    startX: number;
    endX: number;
    fadeFrames: number;
    duration: number;
}) => {

    const frame = useCurrentFrame();

    const scale = interpolate(
        frame,
        [0, duration],
        [startScale, endScale],
        {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
        }
    );

    const translateX = interpolate(
        frame,
        [0, duration],
        [startX, endX],
        {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
        }
    );

    const opacity = interpolate(
        frame,
        [0, fadeFrames],
        [0, 1],
        {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
        }
    );

    return (
        <Img
            src={src}
            style={{
                width: "100%",
                height: "100%",
                objectFit: "cover",
                opacity,
                transform: `translateX(${translateX}px) scale(${scale})`,
            }}
        />
    );
};

export const VideoComposition = () => {

return (

<AbsoluteFill>

"""




def generate_sequence(scene, frame):
    """
    Generate one Remotion Sequence using AI animation values.
    """

    duration = scene.get("duration", 180)
    image = scene.get("image", "")

    animation = get_animation_values(scene)

    return f"""
<Sequence
    from={{{frame}}}
    durationInFrames={{{duration}}}
>

    <AnimatedImage
        src={{staticFile("{image}")}}
        startScale={{{animation["startScale"]}}}
        endScale={{{animation["endScale"]}}}
        startX={{{animation["startX"]}}}
        endX={{{animation["endX"]}}}
        fadeFrames={{{animation["fadeFrames"]}}}
        duration={{{duration}}}
    />

</Sequence>

"""




def generate_footer():

    return """

</AbsoluteFill>

);

};

"""




def script_generator(state: PipelineState) -> PipelineState:

    print("\\n==============================")
    print(" SCRIPT GENERATOR")
    print("==============================")

    storyboard = state.get("storyboard", [])

    if not storyboard:

        print("No storyboard found.")

        state["remotion_script"] = ""

        return state

    output_dir = os.path.join("remotion", "src")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "Video.tsx")

    script = generate_header()

    frame = 0

    for scene in storyboard:

        script += generate_sequence(scene, frame)

        frame += scene.get("duration", 180)

    script += generate_footer()

    with open(output_path, "w", encoding="utf-8") as file:

        file.write(script)

    state["remotion_script"] = script

    print("AI-powered Video.tsx generated successfully.")

    return state