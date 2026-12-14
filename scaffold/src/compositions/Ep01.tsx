import React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { Set, LightSource, Subtitle, SafeGuides } from "./Layers";
import { Character } from "./Character";
import { PALETTE } from "../theme";

const SHOTS = [
  { id: "S01", from: 0, duration: 132, line: "Iyan pulang malam untuk mengambil peninggalan almarhumah neneknya." }, // 5.5 s
  { id: "S02", from: 132, duration: 132, line: "Yang bawa sapu menyandarkan sapunya melintang di pintu kamar belakang." }, // 5.5 s
  { id: "S03", from: 264, duration: 96, line: "Ia tidak tahu arti sapu di pintu itu." }, // 4 s
  { id: "S04", from: 360, duration: 72, line: "Kamar itu penuh barang warga." }, // 3 s
] as const;

export const Ep01: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const walkDelta = interpolate(frame, [Math.round(1.5 * fps), Math.round(3.0 * fps)], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const torchX = 353 + walkDelta;

  return (
    <AbsoluteFill>
      <Sequence durationInFrames={132} from={0} name="S01-scene">
        {/* zIndex 0: RoadSet SVG */}
        <svg
          width="1080"
          height="1920"
          viewBox="0 0 1080 1920"
          style={{ position: "absolute", inset: 0, zIndex: 0 }}
        >
          <rect width="1080" height="1920" fill={PALETTE.world.deep} />
          <rect x="0" y="880" width="1080" height="40" fill={PALETTE.world.mid} fillOpacity={0.7} />
          <rect x="0" y="880" width="200" height="100" fill={PALETTE.world.mid} rx={20} />
          <rect x="880" y="880" width="200" height="100" fill={PALETTE.world.mid} rx={20} />
          <ellipse cx="200" cy="880" rx="50" ry="30" fill={PALETTE.world.mid} />
          <ellipse cx="880" cy="880" rx="50" ry="30" fill={PALETTE.world.mid} />
          <polygon points="440,920 640,920 1080,1920 0,1920" fill={PALETTE.world.mid} fillOpacity={0.55} />
          <rect x={760} y={660} width={24} height={460} fill={PALETTE.world.surface} />
          <rect x={760} y={770} width={280} height={18} fill={PALETTE.world.surface} />
          <rect x={760} y={980} width={280} height={18} fill={PALETTE.world.surface} />
          <rect x={796} y={690} width={26} height={420} fill={PALETTE.world.surface} />
          <rect x={836} y={690} width={26} height={420} fill={PALETTE.world.surface} />
          <rect x={876} y={690} width={26} height={420} fill={PALETTE.world.surface} />
          <rect x={916} y={690} width={26} height={420} fill={PALETTE.world.surface} />
          <rect x={956} y={690} width={26} height={420} fill={PALETTE.world.surface} />
          <rect x={996} y={690} width={26} height={420} fill={PALETTE.world.surface} />
        </svg>

        {/* zIndex 1: TorchLightSpill SVG */}
        <svg
          width="1080"
          height="1920"
          viewBox="0 0 1080 1920"
          style={{ position: "absolute", inset: 0, zIndex: 1 }}
        >
          <defs>
            <filter id="beam-soften">
              <feGaussianBlur stdDeviation="22" />
            </filter>
            <linearGradient id="torch-cone" x1={torchX} y1="856" x2="980" y2="920" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stopColor={PALETTE.accent} stopOpacity="0.55" />
              <stop offset="100%" stopColor={PALETTE.accent} stopOpacity="0" />
            </linearGradient>
            <radialGradient id="torch-base" cx="860" cy="1040" r="170" gradientUnits="userSpaceOnUse">
              <stop offset="0%" stopColor={PALETTE.accent} stopOpacity="0.55" />
              <stop offset="100%" stopColor={PALETTE.accent} stopOpacity="0" />
            </radialGradient>
          </defs>
          <polygon points={`${torchX},856 980,660 980,1180`} fill="url(#torch-cone)" filter="url(#beam-soften)" />
          <ellipse cx={860} cy={1040} rx={170} ry={110} fill="url(#torch-base)" />
        </svg>

        {/* zIndex 2: Cast SVG */}
        <svg
          width="1080"
          height="1920"
          viewBox="0 0 1080 1920"
          style={{ position: "absolute", inset: 0, zIndex: 2 }}
        >
          <Character action="walk" scale={0.85} x={240} y={600}>
            {/* Simple tilted flashlight body */}
            <g transform="translate(83 290) rotate(8)">
              <rect x={0} y={-7} width={44} height={14} rx={3} fill={PALETTE.cast.ink} stroke={PALETTE.cast.paper} strokeWidth={2} />
              <rect x={40} y={-10} width={10} height={20} rx={2} fill={PALETTE.cast.paper} />
            </g>
          </Character>
        </svg>

        {/* zIndex 3: Torch Lens Glow */}
        <svg width="1080" height="1920" viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0, zIndex: 3, pointerEvents: "none" }}>
          <circle cx={torchX} cy={853} r={5} fill={PALETTE.accent} />
        </svg>
      </Sequence>

      <Sequence durationInFrames={132} from={132} name="S02-scene">
        {/* back_room: shared set + single hanging lamp (z 1 spill, z 3 fixture) */}
        <Set>
          <LightSource />
          <svg
            width={1080}
            height={1920}
            viewBox="0 0 1080 1920"
            style={{ position: "absolute", inset: 0, zIndex: 2 }}
          >
            {/* yang bawa sapu: places the broom across the doorway, exits left */}
            <g transform="translate(120 760) scale(0.72)">
              <Character action="set_down">
                <g>
                  <rect x={40} y={180} width={16} height={330} fill={PALETTE.cast.ink} transform="rotate(72 48 345)" />
                  <rect x={-60} y={480} width={220} height={26} fill={PALETTE.cast.ink} rx={4} />
                </g>
              </Character>
            </g>
            {/* Iyan enters from the far edge, watching */}
            <g transform="translate(1010 820) scale(0.75)">
              <Character action="idle" />
            </g>
          </svg>
        </Set>
      </Sequence>

      <Sequence durationInFrames={96} from={264} name="S03-scene">
        {/* back_room medium: Iyan lifts the broom aside at the threshold */}
        <Set>
          <LightSource />
          <svg
            width={1080}
            height={1920}
            viewBox="0 0 1080 1920"
            style={{ position: "absolute", inset: 0, zIndex: 2 }}
          >
            <g transform="translate(430 780) scale(0.95)">
              <Character action="lift">
                <g>
                  <rect x={60} y={120} width={16} height={360} fill={PALETTE.cast.ink} transform="rotate(24 68 300)" />
                  <rect x={-20} y={460} width={200} height={24} fill={PALETTE.cast.ink} rx={4} />
                </g>
              </Character>
            </g>
          </svg>
        </Set>
      </Sequence>

      <Sequence durationInFrames={72} from={360} name="S04-scene">
        {/* back_room wide: Iyan idle near the doorway, no broom prop */}
        <Set>
          <LightSource />
          <svg
            width={1080}
            height={1920}
            viewBox="0 0 1080 1920"
            style={{ position: "absolute", inset: 0, zIndex: 2 }}
          >
            <g transform="translate(360 820) scale(0.88)">
              <Character action="idle" />
            </g>
          </svg>
        </Set>
      </Sequence>

      <div style={{ position: "absolute", inset: 0, zIndex: 10, pointerEvents: "none" }}>
        <Sequence durationInFrames={108} from={12} name="L01">
          <ShotOverlay line={SHOTS[0].line} />
        </Sequence>
        <Sequence durationInFrames={111} from={141} name="L02">
          <ShotOverlay line={SHOTS[1].line} />
        </Sequence>
        <Sequence durationInFrames={66} from={282} name="L03">
          <ShotOverlay line={SHOTS[2].line} />
        </Sequence>
        <Sequence durationInFrames={54} from={369} name="L04">
          <ShotOverlay line={SHOTS[3].line} />
        </Sequence>
      </div>
      <SafeGuides />
    </AbsoluteFill>
  );
};

const ShotOverlay: React.FC<{ line: string }> = ({ line }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  if (!line) return null;
  const fadeOutStart = Math.max(8, durationInFrames - 8);
  const opacity = interpolate(frame, [0, 8, fadeOutStart, durationInFrames], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return <Subtitle text={line} opacity={opacity} />;
};
