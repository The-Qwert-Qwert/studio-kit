import React from "react";
import { AbsoluteFill } from "remotion";
import { PALETTE, SAFE, SHOW_GUIDES, VIDEO } from "../theme";
import { Character } from "./Character";

// A shot is a stack of layers, back to front. This is the whole 2D contract:
// background -> set -> character -> accent prop -> subtitle -> safe-zone guides.
// No camera rig: a "camera move" is a transform on the stack.
export const Set: React.FC<{ children?: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ backgroundColor: PALETTE.tone1 }}>
    {/* back wall */}
    <div
      style={{
        position: "absolute",
        left: 0,
        top: 0,
        width: VIDEO.width,
        height: 1180,
        backgroundColor: PALETTE.tone2,
      }}
    />
    {/* window: the visible light source */}
    <div
      style={{
        position: "absolute",
        left: 690,
        top: 260,
        width: 300,
        height: 420,
        backgroundColor: "#cfe3dc",
        borderRadius: 8,
        boxShadow: `0 0 220px 60px ${PALETTE.tone2}`,
      }}
    />
    {/* desk */}
    <div
      style={{
        position: "absolute",
        left: 0,
        top: 1180,
        width: VIDEO.width,
        height: VIDEO.height - 1180,
        backgroundColor: PALETTE.tone3,
      }}
    />
    {children}
  </AbsoluteFill>
);

export const AccentProp: React.FC = () => (
  // one accent per frame, and it must clear the platform UI
  <div
    style={{
      position: "absolute",
      left: 640,
      top: 1120,
      width: 92,
      height: 108,
      backgroundColor: PALETTE.accent,
      borderRadius: "8px 8px 14px 14px",
    }}
  />
);

export const Subtitle: React.FC<{ text: string; opacity: number }> = ({ text, opacity }) => (
  <div
    style={{
      position: "absolute",
      left: 90,
      right: SAFE.right,
      top: SAFE.subtitleTop,
      height: SAFE.subtitleBottom - SAFE.subtitleTop,
      display: "flex",
      alignItems: "center",
      opacity,
      fontFamily: "Inter, 'DejaVu Sans', system-ui, sans-serif",
      fontSize: 58,
      lineHeight: 1.25,
      fontWeight: 600,
      color: PALETTE.tone2,
      textShadow: `0 4px 18px ${PALETTE.ink}`,
    }}
  >
    {text}
  </div>
);

export const SafeGuides: React.FC = () =>
  SHOW_GUIDES ? (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div
        style={{
          position: "absolute",
          left: 0,
          right: SAFE.right,
          top: SAFE.top,
          bottom: SAFE.bottom,
          border: `3px dashed ${PALETTE.accent}`,
          opacity: 0.55,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: SAFE.subtitleTop,
          height: SAFE.subtitleBottom - SAFE.subtitleTop,
          backgroundColor: "#c05a3222",
        }}
      />
    </AbsoluteFill>
  ) : null;

export { Character };
