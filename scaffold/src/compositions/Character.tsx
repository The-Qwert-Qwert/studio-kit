import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { PALETTE } from "../theme";

export type Action = "idle" | "reach" | "walk" | "set_down" | "lift" | "turn";

export const Character: React.FC<{
  action?: Action;
  x?: number;
  y?: number;
  scale?: number;
  children?: React.ReactNode;
}> = ({ action = "idle", x = 300, y = 700, scale = 1, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const breath = Math.sin((frame / fps) * Math.PI * 0.8) * 3;

  const reachStart = Math.round(0.8 * fps);
  const reachEnd = reachStart + Math.round(0.8 * fps);
  const reach =
    action === "reach"
      ? interpolate(frame, [reachStart, reachEnd], [0, -76], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  const walkStart = Math.round(1.5 * fps);
  const walkEnd = walkStart + Math.round(1.5 * fps);
  const walk =
    action === "walk"
      ? interpolate(frame, [walkStart, walkEnd], [0, 100], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  const setDownStart = Math.round(1.2 * fps);
  const setDownEnd = setDownStart + Math.round(0.7 * fps);
  const setDown =
    action === "set_down"
      ? interpolate(frame, [setDownStart, setDownEnd], [0, 44], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  const liftStart = Math.round(0.8 * fps);
  const liftEnd = liftStart + Math.round(0.8 * fps);
  const lift =
    action === "lift"
      ? interpolate(frame, [liftStart, liftEnd], [36, 0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 0;

  const turnStart = Math.round(0.6 * fps);
  const turnEnd = turnStart + Math.round(1.0 * fps);
  const scaleX =
    action === "turn"
      ? interpolate(frame, [turnStart, turnEnd], [1, 0.72], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : 1;

  return (
    <g
      transform={`translate(${x + walk} ${y + breath + setDown + lift}) scale(${scale * scaleX} ${scale})`}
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

      {/* right arm */}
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

      {/* faceless head */}
      <ellipse cx={0} cy={-24} rx={46} ry={56} fill={PALETTE.cast.paper} stroke={PALETTE.cast.ink} strokeWidth={6} />

      {children}
    </g>
  );
};
