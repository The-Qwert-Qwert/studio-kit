# The generation machine

Recorded 2026-12-06 from the partner's own note (D8). This is the recipe the build is expected
to work on; nothing here is measured by us, and the four checks at the end turn it from a
claim into a fact.

## Hardware

| Item | Value | Note |
| --- | --- | --- |
| CPU | AMD Ryzen 5 5600G | has integrated graphics — the render must not use it |
| RAM | 16 GB DDR4 | above `REQUIRED.md`'s 8 GB comfortable floor |
| GPU | NVIDIA RTX 3060, 12 GB VRAM | NVENC for rendering; also runs local LLMs, one at a time |
| OS | not stated | must be Linux glibc 2.35+ or macOS 15+ (`REQUIRED.md` Tier 2). Windows is not a supported Remotion floor — if it is Windows, this row needs a decision before the build stage |

## Local models it is expected to run

`gemma4:12b` (~8 GB VRAM) for JSON and TypeScript edits; `qwen3.5:9b` (~6.6 GB) or
`qwen2.5-coder:14b` (~9 GB) for Remotion component work, loaded one at a time
(`OLLAMA_MAX_LOADED_MODELS=1`) and unloaded before a render, because 16 GB of system RAM
swaps otherwise. Local TTS candidates: Kokoro 82M (Apache 2.0), Chatterbox (MIT), Qwen3-TTS
(Apache 2.0).

## Rendering

Prove the discrete GPU is the one rendering, not the 5600G's integrated graphics, before any
timed render: `npx remotion gpu --gl=angle`. Render with
`npx remotion render --gl=angle --hardware-acceleration if-possible`, and use
`--video-bitrate` rather than `--crf` so NVENC stays active. `shared/tech-notes.md` records
the failure this produces when the encoder is listed but the device is not usable.

## What this machine does **not** change — read before the first build PR

The partner's workflow note describes a **Remotion 4 + three.js / R3F, 1080×1920, 30 fps**
pipeline. Three of those are refused by decisions already made, and none of them is a
preference:

| Their note says | This project says | Why |
| --- | --- | --- |
| three.js / R3F / `@remotion/three` | **2D only**: Remotion + SVG/canvas layers (D1) | A 3D shot list is not an accepted artefact. The shot contract is a time window over an ordered layer stack |
| 30 fps | **24 fps** (D3) | One number in `theme.ts`; every frame count is `seconds × 24` |
| scratch local TTS now, cloud voice swapped in later | **one voice, chosen once** (D2) | A different engine gives the same line a different duration, so the swap re-times every shot list. "Swapped in later without changing shot timing" is the exact thing D2 forbids |
| "jokes, beats, character dialogue" | **zero dialogue** (D6-era rule, `SERIES.md`) | Every spoken line belongs to the narrator. 6–10 narrator lines plus one closing line |

What survives from their note, and is worth keeping: the GPU render path, the one-model-at-a-
time discipline, the still-gate before motion, and the 11-line ceiling on an episode.

## Prove it in four commands

On that machine, in `scaffold/`:

```
npm install          # ~1 min
npm run typecheck    # 0 errors
npm run still        # out/still.png
npm run render       # out/slice.mp4 — 15 s, 1080x1920, 360 frames at 24 fps
```

Paste the four outputs into the first build PR. Until then, "his machine can build it" is a
claim; after it, a fact.
