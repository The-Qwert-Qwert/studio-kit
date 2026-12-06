# Studio kit

A production system for a **2D, code-rendered short-form series for TikTok**. Every
frame comes from source code — Remotion plus SVG or canvas — so a cut can be
re-rendered from the repository instead of being rebuilt by hand in an editor.
Four roles, each producing one file that the next role can check.

It is a template. The cast, the niche, the language and the look are yours to fill.

## Start here, in three minutes

1. `npm run verify` — tells you whether this machine can build at all.
2. `DIVISION.md` — roles, pipeline, the rules. That is the system.
3. `COLLAB.md` — how work crosses between two people who don't share a tool.
4. Then open `BRIEF-TEMPLATE.md` and fill it. Nothing renders before it's locked.

## What's in the repo

| File | What it gives you |
| --- | --- |
| `WORKFLOW.md` | The order, the gates, branch/PR naming, and how episodes are structured — the page everyone follows |
| `DIVISION.md` | Roles, pipeline, house rules, folder map — the system |
| `DECISIONS.md` | Decisions that override a document, starting with the 2D lock |
| `BRIEF-TEMPLATE.md` | The locked-decisions document, blank |
| `PITCH-TEMPLATE.md` | The shape a story pitch takes before it is built (D14) |
| `docs/pitches/` | Chapter and episode pitches, one branch and one PR each — rejected ones stay with their reason |
| `CHANNEL.md` | Channel name and the instructions that make agents follow the gates |
| `COLLAB.md` | How two people work on one series without sharing a tool, and the splits |
| `HANDOVER.md` | What to send a collaborator, and the paragraph to send with it |
| `REQUIRED.md` | What to install (often nothing) and what not to waste time on |
| `prompts/` | One prompt per role: producer, scriptwriter, director, reviewer |
| `shared/script.schema.json` | The script contract |
| `shared/shotlist.schema.json` | The shot list contract: a time window over a layer stack |
| `shared/tech-notes.md` | Verified render facts: hardware encoding, GPU checks, and the failure it produces |
| `shared/tts-options.md` | Verified voice options: licences, language coverage, why one voice |
| `projects/_template/` | An empty episode with the right shape: brief, script, script.json, shotlist.json |
| `scaffold/` | A runnable 2D Remotion pipeline: layers, character kit, shot stack, verified render |
| `tools/` | `check-script.py`, `check-shotlist.py`, `tts.py`, `vo-status.py`, `check-names.py`, `check-env.sh` |
| `.gitignore` / `.gitattributes` | Renders ignored, voice-over committed on purpose, secrets out, line endings normalised |

## How work flows

```
BRIEF.md ──► script.json ──► audio/*.wav ──► shotlist.json ──► src/ ──► out/*.mp4
 (scope)      (words)        (measured)      (timing)         (build)   (review)
    ▲             ▲               ▲              ▲                ▲          ▲
 producer     scriptwriter    animator       director          animator   director
```

One stage in flight at a time. A stage opens when the previous artefact exists and
is signed, not when someone feels ready.

## The rules that make it work

1. **Voice-over is an artefact, not a render.** A line is performed once, kept, and
   committed, because the TTS cannot reproduce a performance.
2. **Timing comes from measured audio**, never from word counts or estimates.
3. **Voice-over before the shot list.** Write the shot list first and every measured
   line moves it, so the whole list is rewritten.
4. **The shot list owns timing; the script owns words.** One source of truth per
   decision, or the same number appears three ways.
5. **One request, one owner.** Each request gets exactly one role answering it.
6. **A gate before every expensive step**, and notes are frame-referenced
   (`S03 @ 00:04.500`), never "make it punchier".
7. **Renders are disposable; source is the artefact.** Generated VO and generated
   art are the exception: they cannot be reproduced, so they are kept.
8. **Git from the first commit.** A promise of "re-renderable from source" is only
   true if the source is in the repository.

## One entry point

From the repo root — no dependencies here, the renderer's live in `scaffold/`:

```bash
npm run verify      # env check + banned names + shot list + typecheck
npm run setup       # install the scaffold (~1 min, first time only)
npm run still       # one frame, the fastest proof the pipeline works
npm run render      # the 15 s vertical slice (360 frames at 24 fps)
npm run studio      # live preview while you work
npm run gpu:check   # is Chrome using the right GPU?
npm run gpu:prove   # 30-frame hardware-encode test before a full render
npm run render:sw   # software encode (the safe fallback)
```

`tools/vo-status.py` stays a direct call, because it needs a project path:
`python3 tools/vo-status.py --script projects/ep01/script.json --audio projects/ep01/audio`.

## What this kit does not contain

- No art, no cast, no voice, no music licence. Music is a decision, not a missing file.
- No episode. `projects/_template/` is an empty shell with the right shape; the first
  real script is the first piece of work.
- No channel history. The channel starts empty, on purpose.
- No licence. This is a private repository, so all rights are reserved by default.
  Agree in writing who owns the output before work starts.

## First week, in order

1. Fill `BRIEF.md` with the niche, the language, the runtime and the cadence.
2. Write `PLAN.md` from `prompts/producer.md`.
3. Script one 30-second episode with `prompts/scriptwriter.md`; freeze it.
4. Generate the voice-over once per line and measure the durations.
5. Pick the voice from `shared/tts-options.md`, lock it, then measure it. Shot-list it
   with `prompts/director.md`; sign it; check it with `tools/check-shotlist.py`.
6. Build a 15-second slice in the scaffold and review it still first, then in motion.
7. Episode one begins only after the slice passes — on a real upload, for safe zones.
