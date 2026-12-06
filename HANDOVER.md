# Handover — what to give him, and what to ask for

**Superseded in part by D8:** the files below are no longer emailed as a zip. He gets read
access to the repo and works through pull requests, one stage per branch. What he needs is
not a pack, it is a branch, a PR template and the rule that his approval on a stage is a
signature. The table below still says *which* files matter at which stage.

No OpenBot, no install, no account. Four files and one paragraph.

## Send him

| File | Why he needs it |
| --- | --- |
| `BRIEF.md` (filled from `BRIEF-TEMPLATE.md`) | the scope he is agreeing to |
| `DIVISION.md` | the rules and who owns what |
| `COLLAB.md` | how work crosses between the two of you |
| `prompts/<stage>.md` | so his AI produces a file your agents can accept |
| `shared/script.schema.json` | only when he's writing the script |
| `scaffold/` | only when he runs the build — a working 2D pipeline he can `npm install` today |

## The ask (paste with the files)

> Here's how I'd like to work on this: we agree the brief, then each stage is one
> file. Whoever owns a stage writes it, the other person proposes instead of
> rewriting, and nothing moves forward until the owner signs the file.
>
> This pack has the rules (`DIVISION.md`), how we hand files over (`COLLAB.md`), and
> one prompt per stage so your AI returns a file in the right shape
> (`prompts/`). You don't need any particular tool — ChatGPT, Claude, a text
> editor, whatever you already use.
>
> What I need from you now: fill the three blanks in `BRIEF.md` (niche, language,
> cadence) and tell me which split in `COLLAB.md` you want to own. Then I'll send
> you the first stage.

## On your side (this computer, once he answers)

One message to the producer agent in the channel, so the studio treats his files as
real input instead of ignoring them:

> Second person joins the project: `<name>`, role `<split from COLLAB.md>`. He does
> not use OpenBot. His files arrive as `<zip in chat | repo commits>`; treat each as
> an owner-signed artefact for the stage it belongs to. Validate every file against
> its schema before using it, quote the file and line when it fails, and never
> rewrite his text — propose a diff and let the producer relay it.

## What stays on this machine

The build, the renders, the safe-zone measurement, the voice-over and the channel
itself. None of that needs him to have any tooling — he needs to see a render and
say `S03 @ 00:04.500, must fix`.

## If he never picks a split

Start him at **A. Commissioner** (`COLLAB.md`) and hand him one file per stage. It
is reversible: the split only decides who signs, and moving one stage to him later
costs one message, not a restart.
