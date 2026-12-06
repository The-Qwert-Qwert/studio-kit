import React from "react";
import { AbsoluteFill } from "remotion";
import { PALETTE, SAFE, SHOW_GUIDES, VIDEO } from "../theme";
import { Character } from "./Character";

// A shot is a stack of layers, back to front (see shared/style-guide.md):
// bg/set (z 0) -> light-spill (z 1) -> character (z 2) -> light-source (z 3) -> subtitle -> guides.
// Light spill sits strictly behind the cast so colour never composites hue onto a person (D5).
// No camera rig: a "camera move" is a transform on the stack.

// Shared lamp anchor so the light cone and its visible fixture stay locked to one source.
const LAMP_X = 700;
const LAMP_BULB_Y = 504;

export const Set: React.FC<{ children?: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ backgroundColor: PALETTE.world.deep, isolation: "isolate" }}>
    {/* z 0: unlit kampung night interior — strictly PALETTE.world.* tones */}
    <svg
      width={VIDEO.width}
      height={VIDEO.height}
      viewBox={`0 0 ${VIDEO.width} ${VIDEO.height}`}
      style={{ position: "absolute", inset: 0, zIndex: 0 }}
    >
      <defs>
        <linearGradient id="ceiling-shadow" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={PALETTE.world.deep} stopOpacity={0.86} />
          <stop offset="26%" stopColor={PALETTE.world.deep} stopOpacity={0.22} />
          <stop offset="100%" stopColor={PALETTE.world.deep} stopOpacity={0} />
        </linearGradient>
        <linearGradient id="left-shadow" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor={PALETTE.world.deep} stopOpacity={0.8} />
          <stop offset="38%" stopColor={PALETTE.world.deep} stopOpacity={0.18} />
          <stop offset="100%" stopColor={PALETTE.world.deep} stopOpacity={0} />
        </linearGradient>
        <linearGradient id="floor-falloff" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={PALETTE.world.surface} stopOpacity={0.34} />
          <stop offset="48%" stopColor={PALETTE.world.deep} stopOpacity={0.6} />
          <stop offset="100%" stopColor={PALETTE.world.deep} stopOpacity={1} />
        </linearGradient>
      </defs>

      {/* night void / ceiling & deep floor backdrop */}
      <rect x={0} y={0} width={VIDEO.width} height={VIDEO.height} fill={PALETTE.world.deep} />

      {/* damp moss-plaster back wall */}
      <rect x={0} y={190} width={VIDEO.width} height={1290} fill={PALETTE.world.mid} />

      {/* top timber ceiling beam */}
      <rect x={0} y={180} width={VIDEO.width} height={36} fill={PALETTE.world.surface} />
      <rect x={0} y={216} width={VIDEO.width} height={12} fill={PALETTE.world.deep} opacity={0.55} />

      {/* subtle kampung plaster & timber wall posts (no second accent) */}
      <rect x={548} y={216} width={18} height={1264} fill={PALETTE.world.surface} opacity={0.42} />
      <rect x={920} y={216} width={22} height={1264} fill={PALETTE.world.surface} opacity={0.38} />
      {/* damp plaster wainscot rail */}
      <rect x={0} y={1110} width={VIDEO.width} height={14} fill={PALETTE.world.surface} opacity={0.62} />
      <rect x={0} y={1124} width={VIDEO.width} height={356} fill={PALETTE.world.deep} opacity={0.34} />

      {/* dark doorway threshold on far left (blocked frame, night depth) */}
      <rect x={36} y={450} width={214} height={1030} fill={PALETTE.world.surface} />
      <rect x={60} y={474} width={166} height={1006} fill={PALETTE.world.deep} />

      {/* floor plane transitioning from subtle timber tone into deep bottom safe shadow */}
      <rect x={0} y={1480} width={VIDEO.width} height={440} fill={PALETTE.world.deep} />
      <rect x={0} y={1480} width={VIDEO.width} height={320} fill="url(#floor-falloff)" />
      <rect x={0} y={1474} width={VIDEO.width} height={12} fill={PALETTE.world.surface} opacity={0.72} />

      {/* weathered kampung wooden table on the right beneath the hanging lamp */}
      <g>
        {/* soft floor shadow directly under table */}
        <ellipse cx={726} cy={1504} rx={172} ry={18} fill={PALETTE.world.deep} opacity={0.85} />
        {/* recessed shadow behind legs */}
        <rect x={576} y={1214} width={296} height={272} fill={PALETTE.world.deep} opacity={0.62} />
        {/* back legs */}
        <rect x={598} y={1216} width={20} height={268} fill={PALETTE.world.deep} opacity={0.9} />
        <rect x={834} y={1216} width={20} height={268} fill={PALETTE.world.deep} opacity={0.9} />
        {/* front legs */}
        <rect x={572} y={1214} width={28} height={294} fill={PALETTE.world.surface} />
        <rect x={852} y={1214} width={28} height={294} fill={PALETTE.world.surface} />
        {/* apron */}
        <rect x={572} y={1214} width={308} height={32} fill={PALETTE.world.surface} />
        <rect x={572} y={1242} width={308} height={10} fill={PALETTE.world.deep} opacity={0.48} />
        {/* tabletop slab */}
        <rect x={552} y={1184} width={348} height={32} rx={3} fill={PALETTE.world.surface} />
      </g>

      {/* unlit corner falloff — keeps ceiling and left doorway deep */}
      <rect x={0} y={190} width={VIDEO.width} height={1290} fill="url(#ceiling-shadow)" />
      <rect x={0} y={190} width={VIDEO.width} height={1290} fill="url(#left-shadow)" />
    </svg>

    {children}
  </AbsoluteFill>
);

// D5: The accent IS the visible light source — one per frame, clearing the safe zone.
// Exports AccentProp (and LightSource alias) so existing scaffold imports stay intact.
// Renders its light spill at zIndex 1 (behind the monochrome cast at zIndex 2) and its
// physical hanging-lamp fixture at zIndex 3 so no hue ever composites onto a figure.
export const LightSource: React.FC = () => (
  <>
    {/* z 1: motivated amber cone & bounce pool on wall and tabletop — strictly behind cast */}
    <svg
      width={VIDEO.width}
      height={VIDEO.height}
      viewBox={`0 0 ${VIDEO.width} ${VIDEO.height}`}
      style={{ position: "absolute", inset: 0, zIndex: 1, pointerEvents: "none" }}
    >
      <defs>
        {/* feathered soft-edge filter so the beam reads as natural tungsten light, not a hard polygon */}
        <filter id="beam-soften" x="-25%" y="-10%" width="150%" height="130%">
          <feGaussianBlur stdDeviation="24" />
        </filter>
        <filter id="shadow-soften" x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation="10" />
        </filter>

        {/* directional downward beam shaped by the conical lamp shade */}
        <linearGradient
          id="lamp-cone"
          x1={LAMP_X}
          y1={LAMP_BULB_Y - 6}
          x2={LAMP_X}
          y2={1520}
          gradientUnits="userSpaceOnUse"
        >
          <stop offset="0%" stopColor={PALETTE.accent} stopOpacity={0.58} />
          <stop offset="32%" stopColor={PALETTE.accent} stopOpacity={0.28} />
          <stop offset="70%" stopColor={PALETTE.accent} stopOpacity={0.11} />
          <stop offset="100%" stopColor={PALETTE.accent} stopOpacity={0} />
        </linearGradient>

        {/* warm radial glow wrapping the plaster wall behind the lamp and figure's lit side */}
        <radialGradient
          id="lamp-wall-pool"
          cx={LAMP_X}
          cy={LAMP_BULB_Y + 120}
          r={560}
          gradientUnits="userSpaceOnUse"
        >
          <stop offset="0%" stopColor={PALETTE.accent} stopOpacity={0.4} />
          <stop offset="45%" stopColor={PALETTE.accent} stopOpacity={0.16} />
          <stop offset="80%" stopColor={PALETTE.accent} stopOpacity={0.04} />
          <stop offset="100%" stopColor={PALETTE.accent} stopOpacity={0} />
        </radialGradient>

        {/* warm tabletop bounce strictly clipped to the wooden slab */}
        <radialGradient
          id="lamp-table-pool"
          cx={LAMP_X + 12}
          cy={1184}
          r={185}
          gradientUnits="userSpaceOnUse"
        >
          <stop offset="0%" stopColor={PALETTE.accent} stopOpacity={0.58} />
          <stop offset="60%" stopColor={PALETTE.accent} stopOpacity={0.2} />
          <stop offset="100%" stopColor={PALETTE.accent} stopOpacity={0} />
        </radialGradient>

        {/* subtle floor spill beneath/around the table */}
        <radialGradient
          id="lamp-floor-pool"
          cx={LAMP_X + 10}
          cy={1520}
          r={290}
          gradientUnits="userSpaceOnUse"
        >
          <stop offset="0%" stopColor={PALETTE.accent} stopOpacity={0.14} />
          <stop offset="70%" stopColor={PALETTE.accent} stopOpacity={0.04} />
          <stop offset="100%" stopColor={PALETTE.accent} stopOpacity={0} />
        </radialGradient>

        <clipPath id="wall-clip">
          <rect x={0} y={216} width={VIDEO.width} height={1264} />
        </clipPath>
        <clipPath id="shadow-wall-clip">
          <rect x={250} y={216} width={VIDEO.width - 250} height={1264} />
        </clipPath>
        <clipPath id="floor-clip">
          <rect x={0} y={1486} width={VIDEO.width} height={VIDEO.height - 1486} />
        </clipPath>
        <clipPath id="tabletop-clip">
          <rect x={552} y={1184} width={348} height={32} rx={3} />
        </clipPath>
      </defs>

      <g clipPath="url(#wall-clip)">
        {/* ambient bounce off the damp plaster wall */}
        <circle cx={LAMP_X} cy={LAMP_BULB_Y + 120} r={560} fill="url(#lamp-wall-pool)" />

        {/* soft-feathered conical beam from under the shade */}
        <polygon
          points={`${LAMP_X - 66},${LAMP_BULB_Y - 4} ${LAMP_X + 66},${LAMP_BULB_Y - 4} ${
            LAMP_X + 440
          },1520 ${LAMP_X - 500},1520`}
          fill="url(#lamp-cone)"
          filter="url(#beam-soften)"
        />
      </g>

      {/* subtle floor bounce strictly below the baseboard */}
      <g clipPath="url(#floor-clip)">
        <ellipse cx={LAMP_X + 10} cy={1524} rx={270} ry={46} fill="url(#lamp-floor-pool)" />
      </g>

      {/* warm light pool strictly clipped to the wooden tabletop + crisp top bevel catchlight */}
      <g clipPath="url(#tabletop-clip)">
        <rect x={552} y={1184} width={348} height={32} fill="url(#lamp-table-pool)" />
        <rect x={552} y={1184} width={348} height={3} fill={PALETTE.accent} opacity={0.62} />
      </g>

      {/* soft projected wall shadow falling down-left on the plaster wall, away from the lamp */}
      <g clipPath="url(#shadow-wall-clip)" filter="url(#shadow-soften)">
        <path
          d="M 332 958 C 306 944 278 962 268 1004 C 254 1044 246 1084 244 1134 L 222 1480 L 348 1480 L 368 1030 Z"
          fill={PALETTE.world.deep}
          opacity={0.4}
        />
      </g>
    </svg>

    {/* z 3: the visible hanging kampung lamp fixture — clears safe zones (x=700, y=458..534) */}
    <svg
      width={VIDEO.width}
      height={VIDEO.height}
      viewBox={`0 0 ${VIDEO.width} ${VIDEO.height}`}
      style={{ position: "absolute", inset: 0, zIndex: 3, pointerEvents: "none" }}
    >
      <defs>
        {/* tight immediate bloom strictly around the bulb glass, clear of the figure */}
        <radialGradient
          id="bulb-halo"
          cx={LAMP_X}
          cy={LAMP_BULB_Y + 6}
          r={120}
          gradientUnits="userSpaceOnUse"
        >
          <stop offset="0%" stopColor={PALETTE.accent} stopOpacity={0.78} />
          <stop offset="38%" stopColor={PALETTE.accent} stopOpacity={0.26} />
          <stop offset="100%" stopColor={PALETTE.accent} stopOpacity={0} />
        </radialGradient>
      </defs>

      {/* immediate halo around the glowing glass bulb */}
      <circle cx={LAMP_X} cy={LAMP_BULB_Y + 6} r={120} fill="url(#bulb-halo)" />

      {/* ceiling mount canopy attached cleanly to bottom of timber beam (y=216) */}
      <rect x={LAMP_X - 18} y={214} width={36} height={10} rx={3} fill={PALETTE.world.deep} />

      {/* cord descending from ceiling canopy to lamp socket */}
      <line
        x1={LAMP_X}
        y1={222}
        x2={LAMP_X}
        y2={LAMP_BULB_Y - 58}
        stroke={PALETTE.world.deep}
        strokeWidth={6}
      />

      {/* socket collar */}
      <rect
        x={LAMP_X - 16}
        y={LAMP_BULB_Y - 62}
        width={32}
        height={22}
        rx={4}
        fill={PALETTE.world.deep}
      />

      {/* glowing tungsten bulb protruding beneath the enamel shade */}
      <ellipse cx={LAMP_X} cy={LAMP_BULB_Y + 4} rx={24} ry={28} fill={PALETTE.accent} />
      {/* bright incandescent filament core using neutral paper token (zero extra hexes) */}
      <ellipse
        cx={LAMP_X}
        cy={LAMP_BULB_Y + 2}
        rx={12}
        ry={15}
        fill={PALETTE.cast.paper}
        opacity={0.78}
      />
      <path
        d={`M ${LAMP_X - 6} ${LAMP_BULB_Y - 4} Q ${LAMP_X} ${LAMP_BULB_Y + 10} ${
          LAMP_X + 6
        } ${LAMP_BULB_Y - 4}`}
        fill="none"
        stroke={PALETTE.accent}
        strokeWidth={2.5}
      />

      {/* conical tin/enamel lamp shade */}
      <path
        d={`M ${LAMP_X - 24} ${LAMP_BULB_Y - 46} L ${LAMP_X + 24} ${LAMP_BULB_Y - 46} L ${
          LAMP_X + 78
        } ${LAMP_BULB_Y - 6} L ${LAMP_X - 78} ${LAMP_BULB_Y - 6} Z`}
        fill={PALETTE.world.deep}
      />
      {/* warm reflection along underside rim of the shade */}
      <ellipse
        cx={LAMP_X}
        cy={LAMP_BULB_Y - 6}
        rx={78}
        ry={10}
        fill={PALETTE.accent}
        opacity={0.85}
      />
      {/* recessed inner shadow ring inside shade */}
      <ellipse
        cx={LAMP_X}
        cy={LAMP_BULB_Y - 7}
        rx={62}
        ry={6}
        fill={PALETTE.world.surface}
        opacity={0.55}
      />
    </svg>
  </>
);

export const AccentProp = LightSource;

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
      color: PALETTE.cast.paper,
      textShadow: `0 4px 18px ${PALETTE.cast.ink}`,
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
          backgroundColor: `${PALETTE.accent}22`,
        }}
      />
    </AbsoluteFill>
  ) : null;

export { Character };
