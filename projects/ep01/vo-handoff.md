# Voice-over handoff — who runs what, and what comes back

Stage 3 of ep01. The generation side runs the TTS, on the generation machine (D8, D11, D12). This
side does not run it, does not install a model, and does not touch `tools/tts.py` to make it work.
This file is the contract between us so his PR can be checked on numbers instead of on trust.

## Inputs he receives from us

| File | Why |
| --- | --- |
| `projects/ep01/script.json` | **frozen**; 8 lines, `L01`–`L08`, narrator only, sets `road` and `back_room` |
| `shared/tts-options.md` | the licence-checked shortlist, and the traps that waste a day |
| `tools/voice.config.template.json` | the shape of the config, so his lock lands where we read it |
| `shared/style-guide.md` | not needed for VO; the register the series wants is in `SERIES.md` |

He does **not** need our `tts.py`, our repo tooling, or a Python environment on this side. The
interface is files: he reads `script.json`, he returns `audio/*.wav` and `audio/manifest.json`.

## Step 1 — the five-line listening test (before any line of ep01)

Pick candidates from `shared/tts-options.md` and generate **five Bahasa lines in one voice** —
they can be lines from the episode, or throwaway sentences, but they must be Bahasa Indonesia and
read at the register the narrator uses.

Return: `docs/voice-audition/<model>-<voice>/` with the five wavs, plus one short `.md` naming the
model, the voice id, the licence, and a line per question from `shared/tts-options.md`:

1. Does it pronounce the kampung words as a person would, not as a dictionary would?
2. Is it flat enough to be a witness, or does it perform?
3. Does it survive being read slowly, with the eight-second silences this format leaves?
4. Can it hold a whole season without drifting between sessions?
5. Does one line, generated twice, land in the same register? (The duration will differ; the voice
   must not.)

**The owner decides by ear.** That is one listen, and it locks for the season (D2).

## Step 2 — lock the voice

`tools/voice.config.json`, with `"locked": true` and `locked_on`, plus `engine`, `voice`, and the
style sentence. Once this file is committed, changing the voice is a `DECISIONS.md` entry, because
it re-times every shot list we own.

## Step 3 — generate the eight lines, once

- `projects/ep01/audio/L01.wav` … `L08.wav`, one file per line id, 48 kHz or 44.1 kHz, mono is fine.
- **One performance per line.** Never re-request a line that already exists; the engine is not
  deterministic and a second take is a different length.
- Committed, not gitignored. Voice-over is an artefact, not a render.

## Step 4 — the manifest, and this is the part the shot list depends on

`projects/ep01/audio/manifest.json`:

```json
{
  "engine": "<model, e.g. qwen3-tts-0.6b-indonesian>",
  "voice": "<voice id, must match tools/voice.config.json>",
  "fps": 24,
  "lines": [
    {"id": "L01", "file": "L01.wav", "duration_sec": 3.174, "frames": 77, "words": 9},
    {"id": "L02", "file": "L02.wav", "duration_sec": 2.612, "frames": 63, "words": 8}
  ],
  "total_duration_sec": 30.0,
  "total_frames": 720
}
```

- `duration_sec` is the **measured** length of the wav, not an estimate and not rounded to two
  decimals — truncating 3.174 to 3.17 loses a frame at 24 fps.
- `frames` is that duration **ceiling-rounded** into 24 fps frames (`ceil(sec × 24)`), because a
  frame cannot be half-used.
- `total_duration_sec` is the sum of the lines plus the silences between them, and it has to land
  inside the D4 band: 25–40 s, cap 45, target 30. If it does not, we talk before anything is timed.
- The eight ids and their order must match `script.json` exactly. A missing id is a failed stage,
  not a gap we fill later.

## Step 5 — the PR

Branch `ch01/ep01-vo`, base `ch01/ep01`, one PR. Body carries: the manifest numbers, the engine and
voice, `tools/voice.config.json` locked, and — until proposal `0001` merges — the pasted
`verify` output.

## What gets the PR rejected

- A line re-recorded after it was committed, with no `DECISIONS.md` entry.
- Rounded rather than measured durations, or frames computed from words instead of from the wav.
- A voice that differs between lines, or a config that is not `locked`.
- A total outside the D4 band, or an id in the manifest that is not in `script.json`.
- No audition folder: the voice is a season decision, and it is decided by ear before it is used.

## Who reviews what

| Check | Who |
| --- | --- |
| Numbers, ids, band, config locked | producer |
| Auditions every `.wav` for register and performance | director |
| Nothing else — timing is the shot list's job, and it starts only after this merges | — |
