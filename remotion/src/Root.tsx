import React from "react";
import { Composition } from "remotion";
import { VideoComposition } from "./Video";

export const RemotionRoot = () => {
  return (
    <Composition
      id="MyVideo"
      component={VideoComposition}
      durationInFrames={540}
      fps={30}
      width={1920}
      height={1080}
    />
  );
};