# WORKFLOW — the order, the gates, and how work circulates

One page, for everyone. If a rule is not here it is in `DIVISION.md` (roles and house
rules) or `DECISIONS.md` (what changed and why). This page binds them into the order a
stage actually moves in, and the way a branch is named so nobody has to guess.

Rule zero: **a stage opens when the previous artefact exists and is signed, not when
someone feels ready.** Every stage PR proves that with the artefact and the signature.

## 1. The pipeline, in order

| # | Stage | Artefact | Written by | Signed by | Gate that must pass |
| --- | --- | --- | --- | --- | --- |
| 0 | Brief | `BRIEF.md` (+ `projects/epNN/brief.md` per episode) | producer | owner | no row says "open" without a written cost |
| 1 | Look | `scaffold/src/theme.ts`, `shared/style-guide.md` | director | director | a still where a stranger can name the light source |
| 2 | Script | `projects/epNN/script.md` + `script.json` | scriptwriter | **director signs the freeze** | `verify`; the turn survives "and then you realise…" |
| 3 | Voice-over | `projects/epNN/audio/*.wav` + measured durations | generation side | producer checks, director hears | measured, not estimated; total inside the D4 band; one locked voice |
| 4 | Shot list | `projects/epNN/shotlist.json` | director | director | `tools/check-shotlist.py` signed; shots add to the measured total exactly |
| 5 | Build | `src/`, stills, `out/*.mp4` | generation side | director reviews, **G1** decided | no `must` notes open; PG; safe zones respected |
| 6 | Review loop | commits on the same build PR (`slice-v2…v9`) | generation side | director, frame-referenced | `S03 @ 00:04.500` in the note shape, or it is not a note |
| 7 | Delivery | final render + reconciled docs | producer | owner | every number in the docs matches the file it describes |

`npm run verify` runs on every PR: environment, banned names, script against its schema,
the shot list, and the typecheck. A green check is not an approval; the owning role's
approval is the signature, and it is always the other person's (D8).

## 2. Branch and PR naming

Two things per episode: an integration branch that lives as long as the episode, and one
short branch per stage.

| Thing | Name | Example |
| --- | --- | --- |
| Integration branch, per episode | `ch<NN>/ep<NN>` | `ch01/ep01` |
| Stage branch, one per PR | `ch<NN>/ep<NN>-<stage>` | `ch01/ep01-script`, `ch01/ep01-vo`, `ch01/ep01-shotlist`, `ch01/ep01-build` |
| Pre-episode setup (brief, decisions, palette, contracts) | `ch00/setup` | `ch00/setup` |
| A fix to an already-merged artefact | `fix/ch<NN>-ep<NN>-<topic>` | `fix/ch01-ep01-shot03-timing` |
| A proposal | `proposal/<NNNN>-<slug>` | `proposal/0001-verify-on-pr` |

- **One stage, one branch, one PR.** The build PR is the exception in commits only: the
  `v2…v9` fix loop is commits on `ch01/ep01-build`, not nine PRs.
- **A fix that changes an accepted artefact leaves the build PR** and becomes its own PR
  against that file — timing belongs to the shot list, words to the script.
- **PR title:** `<stage> · ch<NN>/ep<NN> · <what it does>`. **PR body:** the artefact, the
  gate it passes, the measured numbers it relies on, and who signs it.
- **Never force-push a branch under review.** Add commits; the reviewer's notes point at
  lines that must still be there.
- **Merge only when** the owning role has approved and `verify` is green. Merged means
  signed, and the merge commit is the record.

## 3. How a series, a chapter and an episode are structured

```
BRIEF.md          series scope — one file, the whole series
DECISIONS.md      every change that overrides a document — append-only, numbered
SERIES.md         the show: premise, cast, rules, sample episodes
PITCH.md          why this show exists at all
WORKFLOW.md       this file: order, gates, circulation
projects/
  ep01/           one folder per episode
    brief.md script.md script.json shotlist.json
    audio/        committed voice-over, never regenerated silently
    src/          the episode's composition
    out/          renders — gitignored, disposable
  ep02/ …         a new folder, never an edit to ep01
```

**Nothing is ever overwritten.** A new episode is a new folder. An earlier episode keeps
its script, its shot list, its audio and its history; adding `ep02` cannot touch `ep01`.
A chapter is a **label, not a folder** — `"chapter": "ch01"` and `chapterTitle` in
`script.json` group episodes without moving them.

**Line ids are chapter-unique and never reused.** ep01 is `L01–L08`, so ep02 starts at
`L09`. That is what stops two episodes from colliding on `audio/L09.wav` and what makes
`tools/tts.py` safe to re-run.

What is disposable, and what is not:

- `out/` — disposable. A render is re-rendered from source; source is the artefact.
- `audio/*.wav` — **committed**, because the TTS cannot reproduce a performance.
- Generated art — committed, for the same reason.
- An episode that is dropped is **never deleted**: `brief.md` gets `Status: abandoned`
  and a `DECISIONS.md` line. The folder stays, because the record of a rejected idea is
  cheaper than the argument to re-litigate it.

## 4. Anything new needs a proposal

A file the kit does not have, a dependency, a format change, a new stage: a numbered
`docs/proposals/NNNN-short-title.md` from `PROPOSAL-TEMPLATE.md`, approved by a PR whose
only job is that file. A proposal that exists only as a paragraph in chat is not a
proposal, and nothing is built for one.

## 5. Who to ask for what

| Question | Owner |
| --- | --- |
| Order, schedule, whether a gate passed, what ships | producer |
| Words, structure, what the narrator says | scriptwriter |
| Look, palette, staging, whether the turn lands | director |
| Voice-over, build, render, frame-level fixes | animator / generation side |
| Money, the account, publishing, overriding a decision | the owner, and only the owner |
