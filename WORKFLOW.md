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
| 1a | **Voice lock** (once, before any line) | `tools/voice.config.json`, `locked: true` | animator, owner decides by ear | owner, on a five-line Bahasa listening test | one engine, one voice, written down before audio exists (D2, D11) |
| 2 | Script | `projects/epNN/script.md` + `script.json` | scriptwriter | **director signs the freeze**; the generation side reviews for buildability | `verify`; the turn survives "and then you realise…" |
| 3 | Voice-over | `projects/epNN/audio/*.wav` + `audio/manifest.json` | generation side | producer checks the numbers, **director auditions every file** | `vo-status.py` reports zero missing; measured, never estimated; total inside the D4 band |
| 4 | Shot list | `projects/epNN/shotlist.md` + `shotlist.json` | director | director signs; the generation side confirms it is buildable first | `check-shotlist.py` signed; shots add to the measured total exactly |
| 5a | Build — **stills gate** | one still per shot | generation side | director approves the stills **before any motion** | framing, light source, accent, PG — each still approved or rejected on its own |
| 5b | Build — the cut | `src/`, `out/slice.mp4` then `out/epNN.mp4` | generation side | director reviews frame-referenced; **G1 is decided on the ep01 slice** | no `must` notes open; PG; safe zones respected |
| 6 | Delivery | final render + reconciled docs | producer | owner | every number in the docs matches the file it describes |

**Two gates that used to be implicit and are now rows:** the voice is locked *before* any
line exists, because a voice change re-times everything after it; and the **safe zones are
measured on `@tqq.mov`** — a real upload — before 5b or delivery signs anything off. Until
then `SAFE` in `theme.ts` is a placeholder and no cut is publishable.

`npm run verify` runs on every PR: environment, banned names, the script against its schema,
the template shot list, and the typecheck. Two honest limits: `check-shotlist` checks
`projects/_template/shotlist.json` today, **not** the episode's own shot list, and proposal
`0001` (run `verify` in CI) is not merged — so **paste the `verify` output in the PR body**
until it is. A green check is not an approval; the owning role's approval is the signature,
and it is always the other person's (D8).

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
| A story pitch | `pitch/<slug>` | `pitch/ep02-children-count`, `pitch/ch02-the-tenants` |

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

**Merge targets:** a stage PR and a `fix/` PR merge into `ch<NN>/ep<NN>`; the episode branch
merges into `main` **at delivery only**. That is what keeps `main` shippable and keeps four
stage PRs from racing each other.

**When a review note changes timing, the cascade is fixed and runs backwards:**

1. If the words change: a `fix/ch<NN>-ep<NN>-script` PR first, with a `DECISIONS.md` line —
   the script is frozen and unfreezing it is a decision, not an edit.
2. Then any line re-recorded: a `fix/...-vo` PR, because the measured duration is what the
   shot list depends on.
3. Then the shot list: a `fix/...-shotlist` PR.
4. Only then does `-build` resume to a new commit, and it syncs by **merge commit, never by
   rebase or force-push**.

A build note that would change timing therefore pauses the build PR. Re-cropping around a
line that is the wrong length is the failure this order exists to prevent.

## 3. How a series, a chapter and an episode are structured

```
BRIEF.md          series scope — one file, the whole series
DECISIONS.md      every change that overrides a document — append-only, numbered
SERIES.md         the show: premise, cast, rules, sample episodes
PITCH.md          why this show exists at all
WORKFLOW.md       this file: order, gates, circulation
shared/
  sets/           the five sets, built once and reused by every episode
  cast/           the character kit and its action library (D5 silhouette rules)
  audio/          room tone and SFX — ep01 has no music, so this is the whole bed (D7)
projects/
  ep01/           one folder per episode
    brief.md script.md script.json
    shotlist.md shotlist.json      the director's treatment + the machine contract
    audio/                        committed voice-over, never regenerated silently
      manifest.json               what exists, its measured duration, its engine
    src/                          the episode's composition, wired to shared/sets + cast
    out/                          renders — gitignored, disposable
  ep02/ …         a new folder, never an edit to ep01
```

The 15-second slice is **a frame window of the episode's own shot list**, not a second shot
list that overwrites the first: `projects/ep01/shotlist.json` stays the whole episode and the
slice renders first 360 frames of it, or a `slice-shotlist.json` beside it. Either way the
episode's list is never replaced by the slice's.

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

## 3a. Story pitches, the chapter kick-off, and when an episode's story is written

### Pitching (D14)

Anyone may pitch — owner, partner, scriptwriter, director. Copy `PITCH-TEMPLATE.md` to
`docs/pitches/ch<NN>-<slug>.md` for a chapter arc or `docs/pitches/ep<NN>-<slug>.md` for a
single episode, on branch `pitch/<slug>`, and open a PR against `main`.

The pitch carries: scope, logline, which of the three rules it tests, cast and sets used with
anything new flagged in bold, the turn in one sentence, and the PG and cultural check. **A pitch
that needs a new figure, set, action or rule carries its own `DECISIONS.md` entry in the same
PR** — the cast table and the five sets are locked, and a pitch is not where they grow quietly.

The owner merges an approved pitch; the director confirms D5, PG and the turn; the producer
confirms scope. A rejected or parked pitch stays in `docs/pitches/` as `Status: rejected` with
its reason. The root `PITCH.md` is never edited by a story pitch.

### Kicking off a new chapter

1. **An approved pitch exists** in `docs/pitches/`, merged, on `main`.
2. **Producer registers the arc** in `SERIES.md` — the chapter's spine and its episode list —
   and in `DECISIONS.md` for anything the pitch flagged as new: a figure, a set, a rule.
3. **Stage 0 for the episode**: `projects/epNN/brief.md` on the branch `ch<NN>/ep<NN>`.
4. Then the normal order: Stage 2 script (freezes) → Stage 3 VO (measured) → Stage 4 shot list
   (signed) → Stage 5 stills, then the cut → Stage 6 delivery.

**Stage 1 (Look) and Stage 1a (Voice Lock) are series-level and do not repeat.** The palette,
the style guide and the locked voice are the same assets for every chapter; a new chapter that
"needs a different look" is a `DECISIONS.md` entry, not a stage. Line ids are chapter-unique, so
**a new chapter starts again at `L01`** while ep02 of the same chapter continues from where
ep01 stopped.

### When an episode's story is written

| What | When | Where |
| --- | --- | --- |
| A high-level idea, a turn, a chapter spine | **anytime** — it is a pitch, and it waits for nothing | `docs/pitches/`, or noted in `SERIES.md` |
| The episode contract: cast, sets, line count, runtime target, publish slot | **Stage 0**, right before the episode enters production | `projects/epNN/brief.md` |
| The words | **Stage 2**, and they must freeze before any voice-over exists | `projects/epNN/script.md` + `script.json` |

Drafting `ep02`'s brief or script **may overlap** with `ep01`'s build PR: separate folders,
separate branches, separate line ids. What never overlaps is one episode's own gate order —
script before voice-over before shot list before build, per episode.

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
