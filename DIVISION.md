# studio — short-form animation division

Goal: a **2D short-form series for TikTok, generated with code**. Every frame comes
from source (Remotion + SVG/canvas layers), lives in git, and can be re-rendered from
source. No manual timeline editing as the source of truth.

**Technique is locked to 2D** (see `DECISIONS.md` D1). three.js, React Three Fiber,
3D rigs and camera rigs are out of scope: a shot is a time window over an ordered
layer stack, and that is the only shot contract this project accepts.

Series name: **KAMPUNG KOSONG** · Niche: **Indonesian-language horror, faceless monochrome figures, 30-second portrait episodes, TikTok first** · Language: **Bahasa Indonesia** (docs and code in English)

## Members

| Role | Agent | Owns | Signs off |
| --- | --- | --- | --- |
| Producer | **Komu** | Delegation, order of work, review gate, delivery, docs | Delivery only |
| Scriptwriter | **Lior** | Premise, logline, beat sheet, dialogue, VO, subtitle timing | Script freeze |
| Director | **Kade** | Story intent, look, palette, shot list, pacing, final taste call | Script and every shot list |
| Animator | *empty (Q11)* | Scene layers, character kit, motion, render pipeline, TTS audio | Every shot still |

One agent may hold more than one role at the start. The rules still apply: the agent
that writes the words does not also sign off the look.

## Pipeline

1. **Brief** (producer) — premise, niche, language, format, cadence, constraints.
   Locked before anything else. `BRIEF.md` is the source of truth.
2. **Script** (scriptwriter) — logline, beat sheet with `MM:SS.mmm` timecodes that
   add up to the target duration, full script, every line with in/out times.
   **Freezes** here. After this, words change only by a decision in `DECISIONS.md`.
3. **Voice-over** (animator) — one line = one request, existing audio is never
   re-requested. Output: committed `.wav` plus **measured** durations.
4. **Shot list** (director) — framing, layers, action, expression, accent prop,
   subtitle timing, per-shot duration, derived from the measured audio. The
   director signs it; the animator does not start before the signature.
5. **Build** (animator) — one composition per episode, timing driven by the shot
   list. Per-shot stills as gates: blocking, then action, then colour.
6. **Review** (director) — frame-referenced notes on a versioned render
   (`slice-v2 … v9`). A failed gate means re-render, not re-crop.
7. **Delivery** (producer) — final render, source committed, docs reconciled.

## House rules

- **One request, one owner.** A request to the channel is answered by exactly one
  agent. Requests that ask one member to combine others' work go to that member.
- **Who owns what.** Character *idea* (nature, flaw, diction) is the scriptwriter's.
  Silhouette, colour and staging are the director's translation of that idea,
  issued as one spec, never as rival options. The animator builds the spec and
  invents nothing. Order, schedule and delivery are the producer's.
- **One name, one character, one file.** Names are fixed before anyone writes.
- **Timecodes** in `MM:SS.mmm`. Shots are `S01`, `S02`. Lines are `L01`, `L02`.
- **One source of truth per decision.** The shot list owns timing, the script owns
  words, `BRIEF.md` owns scope, `DECISIONS.md` owns anything that changed.
- **VO and generated art are artifacts**, not renders: keep them, commit them,
  never regenerate silently.
- **Notes are frame-referenced and actionable** (`S03 @ 00:04.500`).
- **Nobody silently rewrites another role's file.** Propose, or ask.
- **A signature is a PR approval by the owning role** (D8), and the reviewer is always the
  other person. The four stage PRs are ordered: script, VO, shot list, build.
- **A new thing needs a proposal** — `docs/proposals/NNNN-title.md`, approved by PR — before
  it is built. New dependency, new format, new tool: same rule as a new decision.
- **Git from the first commit.** Renders are disposable; source is the artifact.

## 2D specifics

- Build in **layers with an explicit z-order** (background, set, character, prop,
  subtitle, UI-safe overlay). A shot lists its layers, not a camera rig.
- Characters are **vector kits**: head, torso, arms, legs, eyes, mouth as separate
  shapes, plus a small named action library (idle, turn, reach, sit, walk, look).
  Reuse beats invention — eight actions cover a 30-second cut.
- **Mouth shapes are swaps**, not meshes: 3–4 shapes driven by the VO's RMS
  envelope, and narration never moves the mouth.
- **Camera moves are simulated**: pan and zoom on the layer stack, and only because
  a beat needs it, never for decoration.
- **Palette: monochrome cast, coloured world.** Every person is ink line and paper fill with no hue; the world carries three low-saturation tones plus one accent, and **the accent is the visible light source** (D5). One accent prop per frame, and it must clear the platform UI.
- **Safe zones are measured, not assumed**: measure once per account and format on
  a real upload, then write the numbers here and never re-guess them.

## Shot list contract (2D)

Keep: `id`, `in`, `dur`, `framing` (wide/medium/close/insert), `layers` (ordered),
`action`, `expression`, `accentProp`, `subtitle { in, out }`, `intent` (the story
job of the shot). One schema file, and a checker that fails before a render starts.

## Folder map

```
<SERIES>/
  DIVISION.md          this brief (roles, rules)
  BRIEF.md             locked series decisions — source of truth
  DECISIONS.md         every change that overrides BRIEF or a role doc (exists)
  PLAN.md              order of work from here to the first post (producer, stage 1)
  REQUIREMENTS.md      platform, format, monetisation constraints (producer, stage 1)
  projects/<slug>/     one folder per episode or chapter
    brief.md           producer
    script.md|json     scriptwriter, validated against shared/script.schema.json
    shotlist.md|json   director
    src/               animator
    audio/             committed VO, never regenerated silently
    out/               renders, versioned (slice-v1 … slice-vN)
  shared/
    script.schema.json   the script contract (exists)
    shotlist.schema.json the shot list contract (exists)
    tech-notes.md        verified render facts: hardware encoding, GPU checks (exists)
    tts-options.md       verified voice options, licences and language coverage (exists)
    style-guide.md       director's house style, accumulates from stage 2
  scaffold/            runnable 2D Remotion pipeline (layers, character kit, slice)
  prompts/             one prompt per role, for whatever AI chat the other side uses
  PROPOSAL-TEMPLATE.md  the shape a new idea takes before it is built (D8)
  docs/proposals/       proposals, numbered, one per new thing
  tools/
    tts.py             one line = one request, skips existing audio
    vo-status.py       what audio exists, what is missing
    check-script.py    validates script.json against script.schema.json
    check-shotlist.py  rejects a shot list whose numbers don't add up
    check-names.py     fails the build on a banned name
    blocked-names.txt  names that must never appear (checked by check-names.py)
```
