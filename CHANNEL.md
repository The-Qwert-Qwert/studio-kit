# The channel

One channel per series. It is a chat room whose members are agents, not people:
the owner talks, the lead routes each request to exactly one member, and every
answer comes back into the same room with the file it produced.

## Name

`<SERIES> — studio` (rename with the series, never keep the template name).

Lead: the producer agent.
Members: producer, scriptwriter, director, animator. Four, not more — the routing
gets vague past four and one request starts collecting three answers.

A channel holds **agents on one computer only**. A partner never joins it: they
take part through files (script, shot list, notes), and the owner or the producer
relays. See `COLLAB.md` — that is the seam, and it is deliberately a folder.

## Channel instructions (paste this in the channel's Instructions field)

```
Short-form 2D animation series for TikTok. Every frame is rendered from code
(Remotion + SVG/canvas); renders are disposable, source is the artifact.

Language, two lanes, and they do not mix:

- DAILY CONVERSATION in this channel is Bahasa Indonesia — requests, replies,
  questions, disagreements, small talk, everything the people here read.
- WORK OUTPUT is English — documents and their headings, commit messages and their
  bodies, PR titles and bodies, code, comments, variable and branch names, file
  contents, review notes.
- On-screen text, subtitles and voice-over stay Bahasa Indonesia (D7). A Bahasa line
  inside an English document is quoted as it will be spoken, never translated away.
- If a rule or a decision is ambiguous, ask for it in Bahasa; write the record in
  English.

Branch and PR: one integration branch per episode `ch<NN>/ep<NN>`, one stage branch
per PR (`-script`, `-vo`, `-shotlist`, `-build`). One stage, one PR; a fix to an
already-merged artefact is its own PR. See WORKFLOW.md.

Work order is fixed, and nothing skips a gate:
brief -> script (freezes) -> VO with measured durations -> shot list (director
signs) -> build -> frame-referenced review -> delivery.
The shot list owns timing, the script owns words, BRIEF.md owns scope.

One request, one owner. The lead picks one member to answer a request; that member
answers in the channel and writes the files. No member announces intentions as
results, and no member rewrites another member's file.

Voice-over is generated once per line and committed. Never re-request a line that
already exists. Timing comes from measured audio, never from word counts.

Notes must be frame-referenced (`S03 @ 00:04.500`). A failed review gate means
re-render, not re-crop.

Before starting any stage, check that the artefact of the previous stage exists
and is signed. If it is missing, say so in one line instead of starting.
```

## Language lanes

Set by the owner on 2026-12-06, and now part of the instructions above:

- **Daily conversation in the channel: Bahasa Indonesia.** Requests, replies, questions,
  disagreements, small talk — everything a person reads.
- **Work output: English.** Documents and their headings, commit messages and bodies, PR
  titles and bodies, code, comments, variable and branch names, file contents, review notes.
- **On-screen text, subtitles and VO: Bahasa Indonesia** (D7). A Bahasa line inside an
  English document is quoted as it will be spoken, never translated away.

The reason for two lanes rather than one: the people talk in the language the work is in, and
the artefacts are read by whoever picks the repo up next — a collaborator, a model, a stranger
on GitHub. One language for both would either make the conversation stiff or make the repo
harder to hand over.

## Working rhythm

- **The owner speaks in whole briefs.** A request with the goal, the constraint and
  what "done" looks like gets a result; "make it better" gets an argument.
- **One stage in flight.** The next stage starts when the previous artefact exists,
  not when someone feels ready.
- **The producer reconciles the docs at the end of each stage**, because stale
  numbers are the normal failure: one duration ends up stated three different ways
  across five files unless someone owns the arithmetic.
- **Approvals are cheap, rework is not.** Any approval step in the channel should
  sit before the expensive thing (render, publish, spend).
