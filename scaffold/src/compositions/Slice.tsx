import React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame } from "remotion";
import { AccentProp, SafeGuides, Set, Subtitle } from "./Layers";
import { Character } from "./Character";
import { PALETTE } from "../theme";

// The vertical slice: one character, one set, one line, 15 seconds (360 frames at 24 fps).
// It exists to prove the pipeline, not to be the series. Replace the copy, keep
// the shape: shots -> layers -> motion -> subtitle -> safe zones.

const SHOTS = [
  { id: "S01", from: 0, duration: 120, line: "" }, // 5.0 s
  { id: "S02", from: 120, duration: 144, line: "Satu kalimat pendek, diukur dari audio." }, // 6.0 s
  { id: "S03", from: 264, duration: 96, line: "" }, // 4.0 s
] as const;

export const Slice: React.FC = () => {
  const frame = useCurrentFrame();

  // A simulated camera move: the stack scales, nothing in the stack knows about it.
  // 360 frames = the 15 s slice at 24 fps (D3).
  const push = interpolate(frame, [0, 360], [1, 1.06], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ transform: `scale(${push})`, transformOrigin: "50% 60%" }}>
        <Set>
          <svg
            width="1080"
            height="1920"
            viewBox="0 0 1080 1920"
            style={{ position: "absolute", inset: 0, zIndex: 2 }}
          >
            <Character action={frame > 168 ? "reach" : "idle"} x={380} y={940} scale={1.05} />
          </svg>
          <AccentProp />
        </Set>
      </AbsoluteFill>

      {SHOTS.map((shot) => (
        <Sequence key={shot.id} from={shot.from} durationInFrames={shot.duration} name={shot.id}>
          <ShotOverlay line={shot.line} shotStart={shot.from} />
        </Sequence>
      ))}

      <SafeGuides />
    </AbsoluteFill>
  );
};

// Subtitle lives inside its shot, so it can never cross a cut. In the real
// pipeline the in/out comes from the measured audio, not from a fixed fade.
const ShotOverlay: React.FC<{ line: string; shotStart: number }> = ({ line, shotStart }) => {
  const frame = useCurrentFrame();
  if (!line) return null;
  const opacity = interpolate(frame, [0, 8, 150, 158], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return <Subtitle text={line} opacity={opacity} />;
};

// Keep the palette referenced so a lint pass does not treat it as dead code
// when the layer components are swapped out during a rebuild.
export const INK = PALETTE.ink;
