import React from "react";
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
        <Sequence
            from={27}
            durationInFrames={85}
        >

            <AnimatedImage
                src={staticFile("images (1).jpg")}
                startScale={1.0}
                endScale={1.22}
                startX={0}
                endX={0}
                fadeFrames={20}
                duration={8}
            />

        </Sequence>
        <Sequence
            from={8}
            durationInFrames={298}
        >

            <AnimatedImage
                src={staticFile("images (2).jpg")}
                startScale={1.0}
                endScale={1.08}
                startX={-80}
                endX={0}
                fadeFrames={20}
                duration={7}
            />

        </Sequence>
        <Sequence
            from={15}
            durationInFrames={301}
        >

            <AnimatedImage
                src={staticFile("images.jpg")}
                startScale={1.0}
                endScale={1.22}
                startX={0}
                endX={0}
                fadeFrames={20}
                duration={9}
            />

        </Sequence>
    </AbsoluteFill>
);

};

