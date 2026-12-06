# PLAN — from an approved pitch to the first published cut

Owner: producer · Written: 2026-12-06 · No dates on purpose (`prompts/producer.md`: a plan
with invented dates is worse than no plan). The cadence in `BRIEF.md` is 2 per week; the
first slot is set by the owner (Q3), and only then does this become a calendar.

Scope in `BRIEF.md`. Words in the script. Timing in the shot list. Everything that changed
in `DECISIONS.md`. This file owns only the order and the gates.

## Where we are

| Done | Evidence |
| --- | --- |
| Pitch approved | `PITCH.md` (status: approved), merged as PR #1 |
| Technique 2D | D1 |
| One voice, locked before measurement | D2 |
| 24 fps everywhere | D3 |
| 30 s target, band 25–40, cap 45 | D4 |
| Look: monochrome cast, coloured world | D5 |
| Rating PG, Bahasa only, Selasa/Jumat 19.30 WIB, personal account | D6, D7 |
| Series brief locked | `BRIEF.md` — every blocking question answered on 2026-12-06 |
| Episode-1 brief written | `projects/ep01/brief.md` ("Kunci", 30 s target, two sets) |
| Labelled requirement, no install promised | `REQUIRED.md` |

## Stages

| # | Stage | Artefact | Owner | Gate | Done means |
| --- | --- | --- | --- | --- | --- |
| 0a | A story pitch, if a new arc or episode is being proposed first | `docs/pitches/<chNN\|epNN>-<slug>.md` | anyone | owner merges; director checks D5/PG/turn, producer checks scope (D14) | `Status: pitch` becomes merged, and anything new is in `DECISIONS.md` |
| 0 | ~~Lock the brief~~ **done** | `BRIEF.md` locked; `projects/ep01/brief.md` written | producer + owner | owner answered rating, subtitles, slot, account | no row says "open" except deferred ones with a cost written next to them |
| 1 | Voice | a local-TTS adapter in `tools/tts.py` (proposal 0002, D11), then `tools/voice.config.json` with `locked: true` and a lock date | animator, owner decides by ear | one read of one line in that voice | `tools/tts.py` runs (it refuses while `locked` is false) and the wav exists |
| 2 | Palette | `scaffold/src/theme.ts` rewritten to D5 | director | a still that shows one light source and a monochrome figure | `npm run still` produces a frame a stranger can read the light source in |
| 3 | ~~Episode-1 script~~ **frozen** | `projects/ep01/script.json`, 8 lines, 57 words, 30 s provisional | scriptwriter | **freeze signed by the director** on 608d2d9, after one REJECT | `npm run verify` passes and the logline survives "and then you realise…" |
| 4 | Voice-over | `projects/ep01/audio/*.wav` plus measured durations | animator | measurement, not estimate | `python3 tools/vo-status.py` reports every line present, total inside the D4 band |
| 5 | Shot list | `projects/ep01/shotlist.json` | director | director signature | `python3 tools/check-shotlist.py projects/ep01/shotlist.json` passes signed, shots add up to the measured total |
| 6 | The 15 s slice | `out/slice-v1.mp4` (360 frames, 24 fps, exact runtime) | animator | **G1** — a stranger who has not read the brief understands the turn in one watch | still approved first, then motion; frame-referenced notes only |
| 7 | Episode 1 build | `out/ep01-v1.mp4` at the locked runtime | animator | director review, no `must` notes open | every shot matches the signed shot list; safe zones respected |
| 8 | First publish | one upload on the measured account | producer | owner approves the cut and the caption | safe zones measured on the real upload and written into `SAFE`, not guessed |
| 9 | Measure and decide | a retention reading, and G2 | producer | G2 after 4 episodes | the curve past 3 s is read from analytics, not remembered |

Not planned, on purpose: a 16:9 cut, long-form, a second series, a music licence, paid
assets. Each is a decision in `DECISIONS.md` before it is a task.

## The four gates that stop or move us (`PITCH.md`)

| Gate | When | What decides it |
| --- | --- | --- |
| G1 | after the ep01 slice | a stranger understands the turn in one watch |
| G2 | after 4 episodes | do people stay past the first 3 s — the real curve, from analytics |
| G3 | after 8 episodes | returning viewers, and comments quoting a rule back |
| G4 | after 8 episodes | does a Reels/Shorts posting of the same master change anything |

## Known gaps a stage must close before it opens

- **Stage 4** opens only after `tools/check-shotlist.py` validates every
  `projects/*/shotlist.json`, not just `projects/_template/` as `npm run verify` does today.
  Same fix the script contract already got.
- **Stage 1** (voice lock) includes the `tools/tts.py` local adapter, and the adapter also
  makes `tools/vo-status.py` read `engine` from `voice.config.json` instead of hardcoding
  `gemini-3.8-flash-tts`, and emit exact durations with ceiling-rounded 24 fps frame counts
  rather than two-decimal seconds. Both are animator work in one PR.
- **Stage 5b** cannot sign ep01 until the `@tqq.mov` safe zones are measured on a real upload
  and written into `SAFE`.
- `shared/shotlist.schema.json` needs the pre-stage-4 pass described in proposal `0003`.

Story ideas arrive as pitches (`PITCH-TEMPLATE.md`, `docs/pitches/`, D14) and are never edits to
the root `PITCH.md`. An episode's story is written in two moments, not one: the idea can be
pitched any time, the episode contract (`projects/epNN/brief.md`) is written at stage 0 just
before production, and the words at stage 2 where they freeze.

This plan's stage numbers are finer than `WORKFLOW.md`'s (nine here, seven there). Where they
disagree, `WORKFLOW.md` is the order and this file is the detail.

## First three asks

Each names one role and one file. Sent only after stage 0 closes.

1. **Scriptwriter — ep01 script.** Goal: one 30 s episode on rule 1 ("Kunci", `SERIES.md`).
   Input: `BRIEF.md`, `SERIES.md`, `prompts/scriptwriter.md`, `shared/script.schema.json`,
   `projects/_template/`. Output: `projects/ep01/script.json` plus `script.md`. Constraint:
   no dialogue, 6–10 narrator lines plus one closing line, no name outside the cast table.
   Rejected if: the schema fails, a line needs a sentence to be understood, or the turn is
   a jumpscare.
2. **Animator — voice lock.** Goal: one voice locked before any measurement (D2). Input:
   `shared/tts-options.md`, `tools/voice.config.template.json`. Output:
   `tools/voice.config.json` with `locked: true`. Constraint: one voice, one style string,
   no per-line style. Rejected if: the file is unlocked, or any audio exists before the lock.
3. **Director — palette still.** Goal: prove D5 on one frame before any episode is blocked.
   Input: `scaffold/src/theme.ts`, D5, `SERIES.md` look. Output: a rewritten `PALETTE` and
   `out/still.png`. Constraint: monochrome cast, coloured world, one visible light source,
   one accent, and the accent is the light. Rejected if: two accents in frame, a figure
   carries hue, or the light has no visible source.

## Reconciliation this plan carries

- `SAFE` in `theme.ts` is placeholder until measured on the real account (Q4) — nobody
  quotes those numbers as measured.
- `Character.tsx` still takes a `mouthOpen` envelope. The format never lip-syncs: it is
  removed or documented as unused (D5-era cleanup, animator's call before stage 6).
- `README.md`'s "First week, in order" is the kit's default order; this plan supersedes it
  for this series once stage 0 closes.
