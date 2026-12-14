import React from "react";
import { AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Set, LightSource, Subtitle, SafeGuides } from "./Layers";
import { Character } from "./Character";
import { PALETTE } from "../theme";

const SHOTS = [
  { id: "S01", from: 0, duration: 132, line: "Iyan pulang malam untuk mengambil peninggalan almarhumah neneknya." }, // 5.5 s
  { id: "S02", from: 132, duration: 132, line: "Yang bawa sapu menyandarkan sapunya melintang di pintu kamar belakang." }, // 5.5 s
  { id: "S03", from: 264, duration: 96, line: "Ia tidak tahu arti sapu di pintu itu." }, // 4 s
  { id: "S04", from: 360, duration: 72, line: "Kamar itu penuh barang warga." }, // 3 s
  { id: "S05", from: 432, duration: 90, line: "Semuanya masih dipakai. Semuanya masih hangat." }, // 3.75 s
  { id: "S06", from: 522, duration: 114, line: "Di dinding, di paku ketiga dari kiri, tergantung kuncinya sendiri." }, // 4.75 s
  { id: "S07", from: 636, duration: 60, line: "Sudah berkarat." }, // 2.5 s
  { id: "S08", from: 696, duration: 96, line: "Jangan jawab kalau dipanggil pakai barang, bukan nama." }, // 4 s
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


      <Sequence durationInFrames={90} from={432} name="S05-scene">
        {/* back_room medium: Iyan reaches toward the table, halts short of touching */}
        <Set>
          <LightSource />
          <svg
            width={1080}
            height={1920}
            viewBox="0 0 1080 1920"
            style={{ position: "absolute", inset: 0, zIndex: 2 }}
          >
            {/* resting object on the tabletop: grandmother's folded cloth (world tones only) */}
            <rect x={640} y={1160} width={90} height={26} rx={6} fill={PALETTE.world.deep} opacity={0.85} />
            <rect x={655} y={1146} width={60} height={18} rx={6} fill={PALETTE.world.surface} />
            <g transform="translate(430 780) scale(0.95)">
              <Character action="reach" />
            </g>
          </svg>
        </Set>
      </Sequence>

      <Sequence durationInFrames={114} from={522} name="S06-scene">
        {/* back_room medium: Iyan turns from the table to the wall rail, slow push 1.00 -> 1.05 */}
        <Set>
          <LightSource />
          <svg
            width={1080}
            height={1920}
            viewBox="0 0 1080 1920"
            style={{ position: "absolute", inset: 0, zIndex: 2 }}
          >
            {/* wooden peg rail with four nails; nail 3 from the left holds his key */}
            <rect x={330} y={700} width={460} height={22} fill={PALETTE.world.surface} />
            {[0, 1, 2, 3].map((i) => (
              <g key={i}>
                <rect x={380 + i * 110} y={688} width={10} height={46} rx={3} fill={PALETTE.world.deep} />
                {i === 2 && (
                  <g transform={`translate(${380 + i * 110 + 5} 726)`}>
                    <circle cx={0} cy={0} r={9} fill="none" stroke={PALETTE.world.deep} strokeWidth={5} />
                    <rect x={-3} y={6} width={6} height={34} rx={2} fill={PALETTE.world.deep} />
                  </g>
                )}
              </g>
            ))}
            <g transform="translate(360 820) scale(0.88)">
              <Character action="turn">
                {/* grandmother's key ring in hand */}
                <circle cx={70} cy={300} r={16} fill="none" stroke={PALETTE.cast.paper} strokeWidth={5} />
              </Character>
            </g>
          </svg>
        </Set>
      </Sequence>

      <Sequence durationInFrames={60} from={636} name="S07-scene">
        {/* insert: tight on the rail, nails 1-3 countable, rusted key on nail 3 */}
        <Set>
          <LightSource />
          <svg
            width={1080}
            height={1920}
            viewBox="0 0 1080 1920"
            style={{ position: "absolute", inset: 0, zIndex: 2 }}
          >
            {/* rail spans the frame; three nails countable from the left */}
            <rect x={120} y={660} width={840} height={44} rx={4} fill={PALETTE.world.surface} />
            <rect x={120} y={696} width={840} height={8} fill={PALETTE.world.deep} opacity={0.5} />
            {[0, 1, 2].map((i) => (
              <g key={i}>
                <rect x={260 + i * 300} y={626} width={22} height={110} rx={6} fill={PALETTE.world.deep} />
                {/* nail head glint: neutral paper, never accent */}
                <circle cx={271 + i * 300} cy={640} r={5} fill={PALETTE.cast.paper} opacity={0.35} />
              </g>
            ))}
            {/* rusted key hanging on nail 3 from the left (x=860) */}
            <g transform="translate(871 736)">
              <circle cx={0} cy={0} r={26} fill="none" stroke={PALETTE.world.deep} strokeWidth={13} />
              <rect x={-9} y={20} width={18} height={110} rx={5} fill={PALETTE.world.deep} />
              <rect x={-9} y={104} width={34} height={16} rx={4} fill={PALETTE.world.deep} />
              <rect x={-9} y={128} width={26} height={14} rx={4} fill={PALETTE.world.deep} />
              {/* rust pitting: tonal contrast only, never accent */}
              <circle cx={7} cy={52} r={5} fill={PALETTE.world.surface} />
              <circle cx={-4} cy={78} r={4} fill={PALETTE.world.surface} />
              <circle cx={3} cy={96} r={3} fill={PALETTE.world.surface} />
              <circle cx={-6} cy={118} r={3.5} fill={PALETTE.world.surface} />
            </g>
          </svg>
        </Set>
      </Sequence>

      <Sequence durationInFrames={96} from={696} name="S08-scene">
        {/* close: chest-up Iyan left-of-center, unlit torch + key ring, bulb behind right */}
        <Set>
          <LightSource />
          <svg
            width={1080}
            height={1920}
            viewBox="0 0 1080 1920"
            style={{ position: "absolute", inset: 0, zIndex: 2 }}
          >
            <defs>
              <clipPath id="s08-close">
                <rect x={0} y={0} width={1080} height={1210} />
              </clipPath>
            </defs>
            <g clipPath="url(#s08-close)">
              <Character action="idle" x={450} y={430} scale={1.9}>
                {/* unlit torch, silhouette only, in his right hand */}
                <rect x={72} y={260} width={22} height={150} rx={8} fill={PALETTE.cast.ink} transform="rotate(18 83 335)" />
                {/* grandmother's key ring, paper silhouette in his left hand */}
                <circle cx={-83} cy={240} r={26} fill="none" stroke={PALETTE.cast.paper} strokeWidth={8} />
              </Character>
            </g>
          </svg>
        </Set>
      </Sequence>

      {/* D7: narrator wavs mounted per shot at the shotlist offset; no music */}
      <Sequence from={12} durationInFrames={108} name="L01-audio">
        <Audio src={staticFile("audio/ep01/L01.wav")} />
      </Sequence>
      <Sequence from={141} durationInFrames={111} name="L02-audio">
        <Audio src={staticFile("audio/ep01/L02.wav")} />
      </Sequence>
      <Sequence from={282} durationInFrames={66} name="L03-audio">
        <Audio src={staticFile("audio/ep01/L03.wav")} />
      </Sequence>
      <Sequence from={369} durationInFrames={54} name="L04-audio">
        <Audio src={staticFile("audio/ep01/L04.wav")} />
      </Sequence>
      <Sequence from={438} durationInFrames={78} name="L05-audio">
        <Audio src={staticFile("audio/ep01/L05.wav")} />
      </Sequence>
      <Sequence from={528} durationInFrames={102} name="L06-audio">
        <Audio src={staticFile("audio/ep01/L06.wav")} />
      </Sequence>
      <Sequence from={645} durationInFrames={33} name="L07-audio">
        <Audio src={staticFile("audio/ep01/L07.wav")} />
      </Sequence>
      <Sequence from={705} durationInFrames={78} name="L08-audio">
        <Audio src={staticFile("audio/ep01/L08.wav")} />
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
        <Sequence durationInFrames={78} from={438} name="L05">
          <ShotOverlay line={SHOTS[4].line} />
        </Sequence>
        <Sequence durationInFrames={102} from={528} name="L06">
          <ShotOverlay line={SHOTS[5].line} />
        </Sequence>
        <Sequence durationInFrames={33} from={645} name="L07">
          <ShotOverlay line={SHOTS[6].line} />
        </Sequence>
        <Sequence durationInFrames={78} from={705} name="L08">
          <ShotOverlay line={SHOTS[7].line} />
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
