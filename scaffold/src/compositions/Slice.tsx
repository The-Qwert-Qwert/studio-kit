import React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { AccentProp, SafeGuides, Set, Subtitle } from "./Layers";
import { Character } from "./Character";
import { PALETTE, VIDEO } from "../theme";
import { secToFrames, shotWindow, subtitleWindow } from "../timeline";

// The vertical slice: one character, one set, one line, 15 seconds (360 frames at 24 fps).
// It exists to prove the pipeline, not to be the series. Replace the copy, keep
// the shape: shots -> layers -> motion -> subtitle -> safe zones.

type SliceShot = {
  id: string;
  inSec: number;
  durSec: number;
  line: string;
  subtitle?: { inSec: number; outSec: number };
};

const SHOTS: readonly SliceShot[] = [
  { id: "S01", inSec: 0, durSec: 5, line: "" },
  {
    id: "S02",
    inSec: 5,
    durSec: 6,
    line: "Satu kalimat pendek, diukur dari audio.",
    subtitle: { inSec: 5.4, outSec: 10.4 },
  },
  { id: "S03", inSec: 11, durSec: 4, line: "" },
];

const S02_START_FRAME = secToFrames(SHOTS[1].inSec);

export const Slice: React.FC = () => {
  const frame = useCurrentFrame();

  // A simulated camera move: the stack scales, nothing in the stack knows about it.
  // VIDEO.durationInFrames = 360 frames (15 s slice at 24 fps per D3).
  const push = interpolate(frame, [0, VIDEO.durationInFrames], [1, 1.06], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transform: `scale(${push})`, transformOrigin: "50% 60%" }}>
        <Set>
          <svg
            width={VIDEO.width}
            height={VIDEO.height}
            viewBox={`0 0 ${VIDEO.width} ${VIDEO.height}`}
            style={{ position: "absolute", inset: 0 }}
          >
            <Character
              action={frame >= S02_START_FRAME ? "reach" : "idle"}
              actionStartFrame={S02_START_FRAME}
              x={380}
              y={940}
              scale={1.05}
            />
          </svg>
          <AccentProp />
        </Set>
      </AbsoluteFill>

      {SHOTS.map((shot) => {
        const { from, durationInFrames } = shotWindow(shot.inSec, shot.durSec);
        const sub = shot.subtitle
          ? subtitleWindow(shot.subtitle.inSec, shot.subtitle.outSec, shot.inSec)
          : { startFrame: 0, endFrame: durationInFrames };

        return (
          <Sequence key={shot.id} from={from} durationInFrames={durationInFrames} name={shot.id}>
            <ShotOverlay
              line={shot.line}
              startFrame={sub.startFrame}
              endFrame={Math.min(sub.endFrame, durationInFrames)}
            />
          </Sequence>
        );
      })}

      <SafeGuides />
    </AbsoluteFill>
  );
};

// Subtitle lives inside its shot, so it can never cross a cut. Fade duration
// adapts to fps (D3) and stays inside [startFrame, endFrame].
const ShotOverlay: React.FC<{ line: string; startFrame: number; endFrame: number }> = ({
  line,
  startFrame,
  endFrame,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!line) return null;

  const span = Math.max(2, endFrame - startFrame);
  const fade = Math.min(Math.round(0.33 * fps), Math.floor(span / 2));
  const inEnd = startFrame + fade;
  const outStart = Math.max(inEnd, endFrame - fade);

  const opacity = interpolate(frame, [startFrame, inEnd, outStart, endFrame], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return <Subtitle text={line} opacity={opacity} />;
};

// Keep the palette referenced so a lint pass does not treat it as dead code
// when the layer components are swapped out during a rebuild.
export const INK = PALETTE.ink;