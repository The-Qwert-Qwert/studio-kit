import { Composition } from "remotion";
import { Slice } from "./compositions/Slice";
import { Ep01 } from "./compositions/Ep01";
import { VIDEO } from "./theme";

// One composition whose length comes from the shot list, not from a guess.
// Every episode gets its own composition; this is the vertical-slice one.
export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="Slice"
        component={Slice}
        durationInFrames={VIDEO.durationInFrames}
        fps={VIDEO.fps}
        width={VIDEO.width}
        height={VIDEO.height}
      />
      <Composition
        id="Ep01"
        component={Ep01}
        durationInFrames={792}
        fps={VIDEO.fps}
        width={VIDEO.width}
        height={VIDEO.height}
      />
    </>
  );
};
