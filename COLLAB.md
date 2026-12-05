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

## Exchange mechanics — pick one, cheapest first

| Way | Needs from him | Good for | Breaks when |
| --- | --- | --- | --- |
| Shared folder in chat/Drive/WhatsApp (zip per stage) | nothing | first two stages, deciding if you like working together | versions collide, "which file is latest" |
| **One git repo he can reach** (his GitHub account, or his own GitLab, or a repo you both clone) | a GitHub/GitLab account | everything after the brief — versions, diffs, review notes attached to a commit | he doesn't use git |
| One shared doc per stage (Notion/Google Doc) | one account | notes and feedback, never code | long docs drift from the files |

Recommendation: **zip for the brief and the script**, then a repo the moment a
render exists. Renders are the point where "which version" stops being a joke.

## Task splits — pick one, then write it into `BRIEF.md`

| Split | He owns | Your side owns | Good when |
| --- | --- | --- | --- |
| **A. Commissioner** | brief, the final taste call, publishing | everything else: script, look, build, delivery | he has the audience and the niche, not the time |
| **B. Co-writer** | premise, beat sheet, words, VO direction | look, shot list, build, delivery | he writes, you produce |
| **C. Director** | look and feel, shot list, review notes | script, build, delivery | he has a visual eye, and reviewing is what he enjoys |
| **D. Two studios** | his own half, end to end | your half, end to end | two separate series sharing only a format and a review standard |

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
