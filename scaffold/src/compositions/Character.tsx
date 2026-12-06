import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { PALETTE } from "../theme";

// A character is a vector kit: parts are separate shapes, and an action moves the
// parts. Nothing here is imported art, so every pose is re-renderable from source.
//
// The action library is deliberately small: idle, reach, turn, sit, look.
// "reach" is implemented; copy its shape for the rest.

export type Action = "idle" | "reach";

export const Character: React.FC<{
  action?: Action;
  /** Frame (local or composition-global) when the current action starts. */
  actionStartFrame?: number;
  x?: number;
  y?: number;
  scale?: number;
  /** RMS envelope value 0..1 for this frame, drives the mouth. 0 keeps it shut. */
  mouthOpen?: number;
}> = ({
  action = "idle",
  actionStartFrame = 0,
  x = 300,
  y = 700,
  scale = 1,
  mouthOpen = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // idle: a slow breath. Two frames of motion, so the cut never feels frozen.
  const breath = Math.sin((frame / fps) * Math.PI * 0.8) * 4;

  // reach: the arm travels once, over 0.8 s, starting 1 s after actionStartFrame.
  // Expressed in seconds-times-fps so a frame-rate change (D3) does not silently
  // turn a 0.8 s move into a different one.
  const reachStart = actionStartFrame + Math.round(1 * fps);
  const reachEnd = reachStart + Math.round(0.8 * fps);
  const reach =
    action === "reach"
      ? interpolate(frame, [reachStart, reachEnd], [0, -70], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  return (
    <g transform={`translate(${x} ${y + breath}) scale(${scale})`}>
      {/* torso */}
      <rect x={-90} y={90} width={180} height={220} rx={56} fill={PALETTE.tone3} />
      {/* head */}
      <circle cx={0} cy={30} r={78} fill={PALETTE.tone2} />
      {/* hair */}
      <path d="M -78 6 A 78 78 0 0 1 78 6 L 78 -8 A 84 66 0 0 0 -78 -8 Z" fill={PALETTE.tone3} />
      {/* eyes */}
      <circle cx={-26} cy={34} r={7} fill={PALETTE.ink} />
      <circle cx={26} cy={34} r={7} fill={PALETTE.ink} />
      {/* mouth: a swap driven by the VO envelope, never by a guess */}
      {mouthOpen > 0.02 ? (
        <ellipse cx={0} cy={66} rx={16} ry={6 + mouthOpen * 12} fill={PALETTE.ink} />
      ) : (
        <rect x={-14} y={64} width={28} height={4} rx={2} fill={PALETTE.ink} />
      )}
      {/* arm that carries the action */}
      <rect x={62} y={110 + reach} width={34} height={150} rx={17} fill={PALETTE.tone3} />
    </g>
  );
};