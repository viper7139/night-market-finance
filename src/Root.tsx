import { Composition } from "remotion";
import { BirdScene } from "./Bird";

export const Root = () => {
  return (
    <Composition
      id="BirdInSky"
      component={BirdScene}
      durationInFrames={150}
      fps={30}
      width={1920}
      height={1080}
    />
  );
};
