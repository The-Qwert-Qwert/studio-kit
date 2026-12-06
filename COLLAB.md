# How two people work on this without sharing a tool

Nobody in this workflow needs OpenBot, or any particular AI. **The interface is
files.** Each stage writes one file in a fixed shape, and the next stage reads it.
That is what makes the collaboration portable: your friend can use ChatGPT, Claude,
Notion, a text editor or nothing at all, and the work still joins up, because the
folder is the meeting point.

## The contract, in one picture

```
BRIEF.md ──► script.json ──► audio/*.wav ──► shotlist.json ──► src/ ──► out/*.mp4
 (scope)      (words)        (measured)      (timing)         (build)   (review)
    ▲             ▲               ▲              ▲                ▲          ▲
  producer     scriptwriter    animator       director          animator   director
```

Anybody may produce any of those files. The rule is not who owns the tool, it is:
**a file is only accepted if it validates** — `script.json` against the schema,
`shotlist.json` against its schema, a render against the signed shot list. That's
why his side can hand you a document typed in whatever they use, and your agents
can check it in seconds.

## Exchange mechanics — **settled: the repo is the interface**

Superseded by D8: work crosses as pull requests, from the first file. The older options are
kept only to explain what was rejected.

| Way | Chosen | Why / why not |
| --- | --- | --- |
| **One repo, one PR per stage** | **yes (D8)** | a PR carries the file, the diff, the reviewer's note on a commit, and the signature in one place |
| Shared folder in chat/Drive/WhatsApp (zip per stage) | no | versions collide, "which file is latest" — exactly what a PR answers |
| One shared doc per stage (Notion/Google Doc) | no | long docs drift from the files, and the file is the gate |

## Task splits — pick one, then write it into `BRIEF.md`

| Split | He owns | Your side owns | Good when |
| --- | --- | --- | --- |
| **A. Commissioner** | brief, the final taste call, publishing | everything else: script, look, build, delivery | he has the audience and the niche, not the time |
| **B. Co-writer** | premise, beat sheet, words, VO direction | look, shot list, build, delivery | he writes, you produce |
| **C. Director** | look and feel, shot list, review notes | script, build, delivery | he has a visual eye, and reviewing is what he enjoys |
| **D. Two studios** | his own half, end to end | your half, end to end | two separate series sharing only a format and a review standard |
| **E. Think here, build there** ← **chosen (D8)** | **generation**: voice-over, build, render, on his machine | **thinking**: brief, script, look, shot list, review, delivery | two people with the same taste and different hardware |

## Who opens which PR (D8)

Four stage PRs, alternating sides. The side that opens a PR never approves it alone.

| # | PR | Opened by | Reviewed and signed by |
| --- | --- | --- | --- |
| 1 | **script** — `script.md` + `script.json` | **us** (scriptwriter, committed by the producer) | **his side** (reads the story cold), then the director signs the freeze here |
| 2 | **voice-over** — `audio/*.wav` + measured durations + `vo-status` output | **his side** (the generation machine) | **us** — the voice is the locked one (D2) and the numbers are measured, not estimated |
| 3 | **shot list** — `shotlist.json` | **us** (director) | **his side** reviews whether it is buildable with the actions and sets that exist, then the director signs |
| 4 | **build** — `src/`, shot stills, `out/slice.mp4` | **his side** (the generation machine) | **us**, frame-referenced, and **G1** is decided on this PR |

The build PR is one PR with many commits: his fix loop is `slice-v2` … `slice-v9` as commits
on the same branch, each with stills attached — not nine PRs. A fix that changes an accepted
artefact (a line, a shot's duration) leaves the build PR and becomes a PR against the file it
changes, because timing belongs to the shot list and words to the script.

## The PR method (D8)

One stage, one branch, one PR. The PR body carries four things: the artefact, the gate it
passes (`npm run verify` and the stage gate), the measured numbers it relies on, and who
signs it. **An approval by the owning role is the signature** the pipeline asks for, and the
reviewer is always the other side — nobody approves their own artefact alone.

- **The order is fixed:** script PR → VO PR (measured durations) → shot list PR → build PR.
  A shot list PR before the VO PR is rejected on the artefact rule. Generation sits in the
  middle of the pipeline, not at the end.
- **Review notes live on the PR**, in the shape below, frame-referenced. A note that cannot
  name a file or a frame is a conversation, and conversations do not block a merge.
- **A disagreement does not merge.** It becomes a numbered entry in `DECISIONS.md` in the same
  PR, and the entry is what the next stage relies on.
- **New anything needs a proposal.** A file the kit does not have, a tool, a format change, a
  dependency: `docs/proposals/NNNN-short-title.md` from `PROPOSAL-TEMPLATE.md`, approved by
  PR before it is built. A proposal that is only a paragraph in chat is not a proposal.
- **Never force-push a branch under review.** Add commits; the reviewer's notes point at
  lines that must still exist.
- **A render is reviewed as an attachment, not as a binary in the repo.** Renders stay in
  `out/` and out of history; the PR links the file.

Anything below the line is a **decision right**, not a task: whoever owns a stage
signs it off, and the other person proposes instead of rewriting. Splitting by
"who has time this week" is what produces two conflicting versions of one shot list.

## What he actually needs in his hands

Minimum, for every split: `BRIEF.md` (what we're making), `DIVISION.md` (the rules),
and the one file of the stage he owns. Nothing else. Don't send the whole repo to a
commissioner: it makes him responsible for things he didn't ask for.

## Feedback without a shared tool

Ask for notes in exactly this shape, it survives any chat window:

```
S03 @ 00:04.500  | frames 96-112 | "the hand enters too early" | must / should / like
```
`must` blocks a sign-off, `should` is a fix this pass, `like` is a note for the
style guide. Anything that can't name a frame or a file is a conversation, not a note.

## What your agents still do regardless of split

- validate every incoming file against its schema, and say plainly when it fails;
- keep the gates (script frozen, VO measured, shot list signed) so a handover never
  arrives as "here's a rough idea";
- reconcile the docs at the end of each stage, because two people editing prose in
  two tools is exactly how one duration ends up stated three ways.
