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

// D5. Monochrome cast in a low-saturation coloured world.
// Every figure is ink line and paper fill with zero hue (R = G = B) and no facial features.
// The world carries three low-saturation nocturnal tones.
// One visible light source per frame, and the accent IS the light itself — never a decorative prop.
// Colour never touches a person, except once in the season's last shot.
export const PALETTE = {
  // Cast: strictly achromatic (0% saturation, zero hue). Two-tone only.
  cast: {
    ink: "#0d0d0d", // silhouette mass, outlines, limbs, subtitle shadow
    paper: "#dedede", // faceless head/hands fill, neutral highlights, Bahasa subtitles
  },

  // World: three low-saturation nocturnal kampung tones. Never used on a person.
  world: {
    deep: "#121b22", // wet asphalt blue-black: night exterior, ceiling, doorway void, deep shadow
    mid: "#293733", // damp moss-plaster: interior walls, concrete, night foliage
    surface: "#43382e", // weathered kampung timber: wooden table, doorframe, floorboards, shelves
  },

  // Accent: the single visible light source per frame (lamp, torch beam, streetlamp).
  // Never decorative; never paired with a second accent; never composites hue onto cast.
  accent: "#e0a143", // warm tungsten / kerosene / sodium amber

  // Flat aliases preserved for existing scaffold consumers; prefer cast.* and world.* in new code.
  ink: "#0d0d0d",
  tone1: "#121b22",
  tone2: "#293733",
  tone3: "#43382e",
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
