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

---

## Status · 2026-12-06 — the local Indonesian engine is still under research

**Fact for now, and it is recorded as open rather than decided:** the local Bahasa Indonesia
TTS engine is **under research by the generation side**, on the machine that has to run it
(RTX 3060, 12 GB VRAM; Windows 11 under WSL2, D12). The lock in `tools/voice.config.json`
waits on **their five-line Bahasa listening test**, so nothing below is a choice — it is the
shortlist they are testing. D11 stays open until that test names one model and one voice.

Everything in the tables below is **licence and language metadata**, relayed from the
generation side's research and not independently re-checked here. **Prosody quality is
unchecked for all of them.** A permissive licence says we may ship it; it says nothing about
whether it sounds like a neighbour telling you what happened, which is the only register this
series has.

### Candidates that can be licensed and could run on 12 GB VRAM

| Candidate | Licence | Language basis | Fit on this machine |
| --- | --- | --- | --- |
| `alkhrzmy/qwen3-tts-0.6b-indonesian` | Apache 2.0 | finetuned from `Qwen/Qwen3-TTS-12Hz-0.6B-Base` — **the official base covers 10 languages and Indonesian is not one of them**; this community finetune is what adds Bahasa | small, comfortable |
| `grandhigh/Chatterbox-TTS-Indonesian` | Apache 2.0 | finetuned from `ResembleAI/chatterbox` on `grandhigh/SuaraGabungan-ID`; base Chatterbox has no `id` — only this finetune does. GGUF conversions exist | comfortable |
| `rhasspy/piper-voices` → `id_ID-news_tts-medium.onnx` | MIT voice weights (~63 MB), **engine GPL-3.0** | Indonesian voice shipped by Piper | CPU-only, ~zero VRAM — no contention with a render |
| `Ellbendls/csm-1b-indonesian-fine-tuned` | Apache 2.0 | 1B conversational speech model finetuned for Indonesian, 24 kHz output | comfortable |
| `fahadh4ilyas/VibeVoice-7B-ID` | MIT | 7B Indonesian model — **lowest priority, heavy fallback** | tight on 12 GB VRAM / 16 GB RAM; will likely need quantisation |

Two things to test on Piper before it is treated as a candidate rather than a fallback: its
`news_tts` voice is a **newsreader** tone, which is close to the opposite of this narrator,
and the GPL-3.0 engine licence needs a decision if the pipeline ever ships the engine rather
than its output.

### Traps — skip these, do not spend a day on them

| Model | Why it is a trap |
| --- | --- |
| `hexgrad/Kokoro-82M` | card lists **`en` only**. An English voice reading Bahasa measures an English duration |
| base `ResembleAI/chatterbox` | has `ms` (Malay) and **no `id`** — a different language with different pronunciation |
| `facebook/mms-tts-ind` | **CC-BY-NC-4.0** — non-commercial; a personal account that may carry ads cannot use it |
| `Eempostor/F5-TTS-INDO-FINETUNE*` | **CC-BY-NC-4.0** — same trap, Indonesian on the label |
| Fish Speech open checkpoints | non-commercial research licence |

### What the listening test has to answer

One voice, five Bahasa lines, played to the owner — and the answers that lock it or reject it:

1. Does it pronounce the kampung words as a person would, not as a dictionary would?
2. Is it flat enough to be a witness, or does it perform? (A narrator who performs is a
   trailer, and this series is a neighbour telling you what happened.)
3. Does it survive being read slowly, with the eight-second silences this format leaves?
4. Can it hold for a whole season without drifting between sessions?
5. Does one line, generated twice, land in the same register — even though the duration will
   differ? The duration is expected to differ; the voice must not.
