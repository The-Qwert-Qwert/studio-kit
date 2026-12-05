# Studio kit — a code-rendered short-form series, run by agents

This is the production workflow of *Anak Rantau* (3D, Bahasa, TikTok), stripped of
its story and made portable, so a second team can run the same system on its own
computer with its own agents.

**What it is:** a 2D, code-rendered short-form series for TikTok. Every frame comes
from source code (Remotion + SVG/canvas, or a 2D sprite pipeline) — re-renderable,
versioned, no hand-edited timeline. Four roles (Producer, Scriptwriter, Director,
Animator) work in one channel, and every stage hands over a file the next role can
check.

## Start here, in three minutes

1. Run `npm run verify` — it tells you whether this machine can build at all.
2. Read `DIVISION.md` — roles, pipeline, the eight rules. That is the system.
3. Read `COLLAB.md` — how work crosses between two people who don't share a tool.
4. Only then open `BRIEF-TEMPLATE.md` and fill it. Nothing renders before it's locked.

## Read in this order

| File | What it gives you |
| --- | --- |
| `DIVISION.md` | Roles, pipeline, house rules, folder map — the system |
| `CHANNEL.md` | What to name the channel and the instructions to paste into it |
| `REQUIRED.md` | What to install (usually nothing) and what not to |
| `COLLAB.md` | How two people work on one series without sharing a tool, and the splits |
| `HANDOVER.md` | What to send him, and the one paragraph to send with it |
| `BRIEF-TEMPLATE.md` | The locked-decisions document, blank |
| `prompts/` | One prompt per stage, for whatever AI chat the other side uses |
| `shared/script.schema.json` | The script contract |
| `shared/shotlist.schema.json` | The 2D shot list contract: a time window over a layer stack |
| `projects/_template/` | An empty episode with the right shape: brief, script, script.json, shotlist.json |
| `scaffold/` | A runnable 2D Remotion pipeline: layers, character kit, shot stack, verified render |
| `tools/` | `tts.py`, `vo-status.py`, `check-names.py` — the rules, made executable |
| `.gitignore` | Renders ignored, voice-over committed on purpose, secrets out |

## What carries over unchanged (the valuable part)

1. **VO is an artifact, not a render.** The TTS never performs a line twice, so the
   script freezes before any audio is made, and the audio is committed.
2. **Timing comes from measured audio**, never word counts or estimates.
3. **VO before the shot list.** Discover this the cheap way: if you write the shot
   list first, every measured line moves and the whole list is rewritten.
4. **The shot list owns timing; the script owns words.** One source of truth per
   decision, or the same number appears three ways.
5. **One request, one owner.** Every request to the channel gets exactly one agent
   answering it. Three answers to one taste question is how a cast of nine appears.
6. **A gate before every expensive step**, and notes are frame-referenced
   (`S03 @ 00:04.500`), never "make it punchier".
7. **Renders are disposable; source is the artifact.** But generated VO and
   generated art are artifacts, because they cannot be reproduced.
8. **Git from commit one.** The original project learned this late; its docs
   promised "re-renderable from source" when source was only on one disk.

## What must change for 2D

- **The animator's craft**: no rigs, meshes or materials. Layers and z-order,
  vector character kits (head/body/arms as separate shapes), an action library,
  mouth-shape swaps for lip-flap, simulated camera moves (pan/zoom the layer stack).
- **The shot list contract**: our 3D version carries camera-rig keys that mean
  nothing in 2D — keep `id`, `in`, `dur`, `framing`, `layers`, `action`,
  `expression`, `accentProp`, `subtitle`, and drop the 3D camera block.
- **Safe zones**: re-measure them against the real account and format. Copying our
  numbers (subtitle band, `x<=860`) is guessing.
- **Language and voice**: ours is Indonesian with one locked voice; yours is a
  fresh decision, locked the same way.
- **The look**: three tones plus one accent was our house style, not a law.

## What this kit does not contain

- No art, no cast, no voice, no music licence. Music stays an open question until
  it is licensed — that is a decision, not a missing file.
- No episode. `projects/_template/` is an empty shell with the right shape; the
  first real script is the first piece of work.
- No channel history. The channel starts empty, on purpose.
- No licence. It is a private repo, so all rights are reserved by default; say who
  owns the output before you both assume something.

## One entry point

From the repo root — no dependencies to install here, the renderer's are in
`scaffold/`:

```bash
npm run verify      # env check + banned names + typecheck
npm run setup       # install the scaffold (~1 min, first time only)
npm run still       # one frame, the fastest proof the pipeline works
npm run render      # the 15 s vertical slice
npm run studio      # live preview while you work
```

`tools/vo-status.py` stays a direct call, because it needs a project path:
`python3 tools/vo-status.py --script projects/ep01/script.json --audio projects/ep01/audio`.

## What the other side needs

Nothing installed. A folder to drop files in (zip, chat, Drive) or a git repo once
renders exist, and a prompt from `prompts/` for whatever AI they already use. See
`COLLAB.md` for the mechanics and the four possible task splits, `HANDOVER.md` for
the send.

## On this computer, in order

1. Fill `BRIEF.md` with the three blanks only he can answer (niche, language,
   cadence) — nothing is rendered before it is locked.
2. Create the channel (`CHANNEL.md`), producer as lead, three roles assigned.
3. First deliverable is a **15-second vertical slice**: one character, one set, one
   measured line of VO, taken through review. Not episode one. Nothing about the
   2D renderer is trusted until the slice passes on a real upload.
