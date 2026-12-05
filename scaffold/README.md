# scaffold — a working 2D vertical pipeline in one folder

A real, runnable Remotion project: layers, a vector character kit, a shot stack, a
subtitle band and safe-zone guides. It renders a 15-second vertical slice out of the
box. Replace the copy and the set; keep the shape.

```bash
npm install          # ~1 min, 247 packages
npm run typecheck    # tsc, no emit
npm run still        # out/still.png, one frame — the fastest proof it works
npm run render       # out/slice.mp4, 15 s, 1080x1920
npm run studio       # live preview while you work
```

No Chrome install: Remotion downloads Chrome Headless Shell into `node_modules` on
the first `still` or `render`. Expect that first call to be slower.

## What each file is for

| File | Why it exists |
| --- | --- |
| `src/theme.ts` | frame size, fps, duration, palette, safe zones — one place, no magic numbers in components |
| `src/Root.tsx` | compositions. One per episode; the slice one is here |
| `src/compositions/Slice.tsx` | the shot stack: shots as `<Sequence>`, a simulated camera push, subtitles inside their shot |
| `src/compositions/Layers.tsx` | background → set → character → accent prop → subtitle → guides. A "camera move" is a transform on this stack |
| `src/compositions/Character.tsx` | the vector kit: head, torso, arms, mouth as separate shapes + a two-action library (`idle`, `reach`) |

## The conventions in this scaffold, and why

- **A shot is a time window, not a scene.** `S02` starts at frame 150 and lasts 180
  frames because the measured audio said so. Change the number, not the code.
- **Subtitles live inside their `<Sequence>`**, so a subtitle can never cross a cut.
- **One accent prop per frame** (`AccentProp`), and it must clear the safe zone.
- **The mouth is a swap driven by an envelope value**, not an animation: pass the
  RMS value from the VO manifest and narration passes `0`.
- **Safe zones are constants with a comment that says they are placeholders.** Measure
  once on a real upload, write the numbers in `theme.ts`, and stop guessing.
- **`SHOW_GUIDES`** is `true` while blocking a shot, `false` for anything reviewed.

## What to build next, in order

1. A second composition for a real episode, `Ep01`, with its duration from the
   signed shot list.
2. A shot-list loader: read `shotlist.json`, map `shots[]` straight to `<Sequence>`.
   Until then the numbers are typed twice and will drift.
3. The action library: `turn`, `sit`, `walk`, `look` — copied from `reach`.
4. Audio: `<Audio src={staticFile("L01.wav")}/>` plus the subtitle in/out from the
   measured manifest.
