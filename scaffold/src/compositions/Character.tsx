import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { PALETTE } from "../theme";

// A character is a vector kit: parts are separate shapes, and an action moves the
// parts. Nothing here is imported art, so every pose is re-renderable from source.
//
// D5 look contract: strictly monochrome two-tone (PALETTE.cast.ink and PALETTE.cast.paper),
// zero hue, zero facial features. Identity is carried by the prop, not the face.
//
// The action library is deliberately small: idle, reach, turn, sit, look.
// "reach" is implemented; copy its shape for the rest.

export type Action = "idle" | "reach" | "walk" | "set_down" | "lift" | "turn";

export const Character: React.FC<{
  action?: Action;
  x?: number;
  y?: number;
  scale?: number;
  /**
   * Unused in KAMPUNG KOSONG (zero dialogue, faceless cast per D5; narration never
   * moves a mouth). Retained on the prop signature for compatibility until stage-6
   * animator cleanup removes it.
   */
  mouthOpen?: number;
}> = ({ action = "idle", x = 300, y = 700, scale = 1 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // idle: a slow breath. Subtle motion so a locked frame never reads as frozen art.
  const breath = Math.sin((frame / fps) * Math.PI * 0.8) * 3;

  // reach: the arm travels once, over 0.8 s, starting 1 s in.
  // Expressed in seconds-times-fps so a frame-rate change (D3) does not silently
  // turn a 0.8 s move into a different one.
  const reachStart = Math.round(1 * fps);
  const reachEnd = reachStart + Math.round(0.8 * fps);
  const reach =
    action === "reach"
      ? interpolate(frame, [reachStart, reachEnd], [0, -76], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  // walk: the character moves horizontally over 1.5 s, starting 2 s in.
  const walkStart = Math.round(2 * fps);
  const walkEnd = walkStart + Math.round(1.5 * fps);
  const walk =
    action === "walk"
      ? interpolate(frame, [walkStart, walkEnd], [0, 100], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  // set_down: the character bends down over 0.5 s, starting 3 s in.
  const setDownStart = Math.round(3 * fps);
  const setDownEnd = setDownStart + Math.round(0.5 * fps);
  const setDown =
    action === "set_down"
      ? interpolate(frame, [setDownStart, setDownEnd], [0, -50], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  // lift: the character lifts up over 0.5 s, starting 4 s in.
  const liftStart = Math.round(4 * fps);
  const liftEnd = liftStart + Math.round(0.5 * fps);
  const lift =
    action === "lift"
      ? interpolate(frame, [liftStart, liftEnd], [0, 50], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  // turn: the character turns 90 degrees over 1 s, starting 5 s in.
  const turnStart = Math.round(5 * fps);
  const turnEnd = turnStart + Math.round(1 * fps);
  const turn =
    action === "turn"
      ? interpolate(frame, [turnStart, turnEnd], [0, Math.PI / 2], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  return (
    <g
      transform={`translate(${x + walk} ${y + breath + setDown + lift}) scale(${scale}) rotate(${(turn * 180) / Math.PI})`}
    >
      {/* legs: grounded silhouette standing on the room floor */}
      <path
        d="M -54 326 L -10 326 L -14 584 C -14 596 -52 596 -52 584 Z"
        fill={PALETTE.cast.ink}
      />
      <path
        d="M 10 326 L 54 326 L 52 584 C 52 596 14 596 14 584 Z"
        fill={PALETTE.cast.ink}
      />

      {/* torso: natural sloped shoulders curving smoothly into coat/shirt silhouette */}
      <path
        d="M -18 46 L 18 46 C 54 50 84 68 88 104 L 74 340 L -74 340 L -88 104 C -84 68 -54 50 -18 46 Z"
        fill={PALETTE.cast.ink}
      />

      {/* neck */}
      <rect x={-16} y={20} width={32} height={36} fill={PALETTE.cast.ink} />

      {/* resting left arm flowing smoothly from left shoulder + monochrome paper hand */}
      <path
        d="M -78 78 C -96 86 -104 114 -102 152 L -96 276 C -95 288 -70 288 -70 276 L -66 138 Z"
        fill={PALETTE.cast.ink}
      />
      <ellipse
        cx={-83}
        cy={290}
        rx={12}
        ry={16}
        fill={PALETTE.cast.paper}
        stroke={PALETTE.cast.ink}
        strokeWidth={4}
      />

      {/* right arm carrying the action + monochrome paper hand */}
      <g transform={`translate(0 ${reach})`}>
        <path
          d="M 78 78 C 96 86 104 114 102 152 L 96 276 C 95 288 70 288 70 276 L 66 138 Z"
          fill={PALETTE.cast.ink}
        />
        <ellipse
          cx={83}
          cy={290}
          rx={12}
          ry={16}
          fill={PALETTE.cast.paper}
          stroke={PALETTE.cast.ink}
          strokeWidth={4}
        />
      </g>

      {/* head: blank neutral paper oval outlined in ink — no eyes, no mouth, zero hue */}
      <ellipse
        cx={0}
        cy={-24}
        rx={46}
        ry={56}
        fill={PALETTE.cast.paper}
        stroke={PALETTE.cast.ink}
        strokeWidth={6}
      />
    </g>
  );
};
