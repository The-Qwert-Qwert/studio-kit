// One source of truth for the frame, the palette and the safe zones.
// Change a number here, not in a component.

export const VIDEO = {
  width: 1080,
  height: 1920,
  fps: 24, // D3. Every frame count in this repo is seconds * 24.
  // 15-second vertical slice (360 frames). An episode's length comes from the shot list.
  durationInFrames: 360,
} as const;

// D4. The duration policy, so no component or document invents its own number.
export const EPISODE = {
  targetSeconds: 30,
  minSeconds: 25,
  maxSeconds: 40,
  hardCapSeconds: 45,
} as const;

// Three tones plus one accent. Every light has a visible source.
export const PALETTE = {
  tone1: "#10231f", // deepest: the set behind everything
  tone2: "#e8dfd2", // mid: walls, paper, skin highlights
  tone3: "#6b4f3a", // furniture, hair, line work
  accent: "#c05a32", // ONE accent prop per frame, never decorative
  ink: "#0b1512", // text and outlines
} as const;

// Measured on a real upload, per account and format. These are placeholders:
// replace them with your own measurement before the first publish, and never
// re-guess them in a component.
export const SAFE = {
  top: 220, // platform header / account chrome
  bottom: 420, // caption, sound, actions
  right: 220, // action rail
  subtitleTop: 1200,
  subtitleBottom: 1360,
} as const;

// A vertical slice is reviewed as a still first, then as motion.
export const SHOW_GUIDES = false; // true in Studio while blocking, false for renders
