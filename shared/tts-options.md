# Voice-over options, verified

Facts only, each with what was checked and when. Pick one, write it into
`tools/voice.config.json`, set `"locked": true`, and never run two voices for one
series (see `DECISIONS.md` D2).

Checked 6 Dec 2026 against each model's Hugging Face metadata and the Remotion docs.
Nothing here was inferred; where a fact was not verifiable it says so.

## The local candidates

| Model | Licence (verified) | Language metadata (verified) | Judgement |
| --- | --- | --- | --- |
| `hexgrad/Kokoro-82M` | Apache-2.0 | card metadata lists **`en` only** | Fine for an English series. **Not usable for scratch timing in another language**: an English read of a non-English line measures an English voice, not yours. |
| `ResembleAI/chatterbox` | MIT | 23 languages: ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, **ms**, nl, no, pl, pt, ru, sv, sw, tr, zh | No `id` (Indonesian) in the metadata. `ms` (Malay) is the nearest; it is a different language with different pronunciation, so treat it as a stopgap, not a lock. |
| `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (and `-CustomVoice`, `-0.6B`) | Apache-2.0 | multilingual; the model family is public on Hugging Face | The only one of the three with community Indonesian finetunes published (e.g. `alkhrzmy/qwen3-tts-0.6b-indonesian`). Quality of those finetunes was **not** checked. |

## The cloud candidate the tooling already supports

`tools/tts.py` calls one provider endpoint (Gemini TTS by default, configured in
`tools/voice.config.json`). It writes a `.wav`, its measured duration, an RMS
envelope and a cache key per line, and refuses to run on an unlocked config.

## The rule that follows from the numbers

The API is not deterministic: identical text with identical settings has produced
different durations on two calls (measured 5.13 s and 6.14 s, sample correlation near
zero). So:

1. A line is performed **once** and committed. `tts.py` skips audio that exists;
   `--force` and `--rebuild-stale` are deliberate, not automatic.
2. The scratch read and the final read must be the **same voice**, because a different
   voice is a different duration, and the shot list is built on durations.
3. If the voice ever changes, the shot list is re-measured and rebuilt. There is no
   "swap the voice without touching timing".

## What is still unknown

- Which voice, and whether its pronunciation of the series language is good enough.
  That needs a listening test: five lines, one voice, played to the owner.
- Whether a local model fits the build machine at the same time as a render. Measure
  it; do not assume.
