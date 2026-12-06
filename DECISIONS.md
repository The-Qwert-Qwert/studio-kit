# Decisions

Anything that changes `BRIEF.md` or a role document is recorded here, with the date
and the reason. A decision is not a preference: it is what the next stage may rely on.

Format: `D<n> · date · decider · decision · why · what it overrides`.

---

## D1 · 2026-12-06 · owner · the technique is 2D, code-rendered

**Decision.** The series is rendered in 2D: Remotion with SVG/canvas layers, a vector
character kit, and a shot list that is a time window over an ordered layer stack.

**Out of scope.** three.js, React Three Fiber, 3D rigs, meshes, materials and camera
rigs. A 3D shot list is not an accepted artefact.

**Why.** The shot list contract, the scaffold and the review loop in this repo are 2D.
Mixing in 3D means a second contract, a second pipeline and two answers to "what does
this shot look like".

**Overrides.** Nothing. It fixes wording in `DIVISION.md` that allowed "or a 2D sprite
pipeline": the technique is 2D in layers, chosen once, here.

---

## D2 · 2026-12-06 · owner · the voice is one voice, chosen before it is measured

**Decision.** Exactly one voice is used per series, and it is the voice used for the
scratch read as well as the final read. The voice is written into
`tools/voice.config.json` and locked there before the first line is generated.

**Why.** Timing comes from measured audio. Two engines, or two voices, produce two
different durations for the same line, so a scratch read in one voice cannot be
swapped for a final read in another without re-measuring and rebuilding the shot list.

**Overrides.** Any plan that reads "generate scratch audio locally, then swap in the
final cloud voice later without changing the shot timing". That swap changes the
timing by construction.

**Still open.** Which voice. See `shared/tts-options.md` for the verified options and
their language coverage. Until it is chosen, no VO is generated.

---

## D3 · 2026-12-06 · owner · the frame rate is 24 fps, everywhere

**Decision.** Every composition renders at **24 fps**. It is a single number in
`scaffold/src/theme.ts` (`VIDEO.fps`), and no component may hardcode a frame rate.

**Why.** 24 is the rate the audience reads as "film" rather than "phone video", which is
the register this series wants; it is a third fewer frames to render and encode than 30
for identical duration, which matters for a two-person cadence; and a 30 s episode at
24 fps is 720 frames — a number small enough to keep in your head when shot-listing.

**What this changes.** Frame counts everywhere are now `seconds × 24`:
a 15 s slice is 360 frames, 30 s is 720, 45 s is 1080. Any document that states a frame
count at 30 fps is wrong and must be recomputed, not rounded.

**Overrides.** `scaffold/src/theme.ts` (`fps: 30` → `24`), the slice shot breakdown
(450 frames → 360), the reach interpolation in `Character.tsx` (frame 30–54 → 24–43) and
the verification line in `REQUIRED.md` that recorded a 30 fps output.

---

## D4 · 2026-12-06 · owner · an episode is 30 s, band 25–40 s, hard cap 45 s

**Decision.** Target runtime is **30 s** per episode. Anything from 25 to 40 s is inside
the band and needs no permission; above 40 s needs a reason in the episode brief, and
45 s is a hard ceiling. Duration is still carried per episode (`targetDurationSec` in the
brief and the shot list), never assumed.

**Why 30, and on what evidence.** Published social benchmarks disagree with each other
and none of them is about Indonesian horror fiction, so this is a judgement with the
cards on the table:

- Metricool's TikTok length guide (2025) argues completion rate is the metric that
  decides distribution — "a 100% completion rate on a 15-second video is easier to
  achieve, and therefore often performs better than a 20% completion rate on a
  60-minute video" — and still treats "up to 60 seconds" as the form that is "highly
  effective for trends and immediate engagement".
- Buffer's TikTok statistics study (published 30 Jul 2025, their own platform data) finds
  videos of **3–10 minutes** now outperform ultra-short ones on engagement and watch
  time. That is about their scheduling users' content — brands, tutorials, talking heads —
  and it does not transfer to a 30-second horror turn.
- Our own content sets the floor: 6–10 narrator lines at a natural narration pace is
  roughly 24–36 s of speech, before two silences of 1–2 s. **Under 25 s the script is
  being cut to fit the clock, which is the wrong way round.**

So 30 s is where the story finishes naturally and completion is still realistic. It is
also the cheapest episode to make twice a week.

**What would overturn it.** If retention at 30 s is strong across four episodes, the test
is 45 s on the same series — one variable, not a new format. If completion at 30 s is
poor, the fix is the hook and the turn, not a shorter video.

**Overrides.** Any statement in `PITCH.md`, `SERIES.md` or `BRIEF-TEMPLATE.md` that a
45–60 s episode is the standard; the `--runtime 45` examples in the tool docs become 30.

---

## D5 · 2026-12-06 · owner · the look is monochrome cast in a coloured world

**Decision.** Every person on screen is monochrome — ink line, paper fill, no hue, no
facial features. The world around them carries colour, low-saturation, with **one visible
light source per frame**. One accent per frame, and the accent **is the light itself**
(torch beam, kerosene lamp, phone screen). Colour never touches a person, with exactly one
exception: the season's last shot.

**Why.** A prop reads at thumbnail size where a face does not, so identity has to be the
object carried — which is also the series' continuity engine (rule 3, props change hands).
Because no person has hue, the first time colour touches a figure means something specific,
and can be spent once. The reference captures support the craft half of this: the one
channel in the table that reads well lights its frame (Bayangan Lilin, 39K), and the two
flat grey ones read as cheap.

**Overrides.** `BRIEF-TEMPLATE.md`'s "three tones plus one accent" as a description of the
*cast*; the palette block in `scaffold/src/theme.ts` (`PALETTE`) is rewritten to this spec
**before any frame is blocked** — the accent stops being a decorative prop colour and
becomes the light source. `DIVISION.md`'s palette line inherits the same change.

**Numbering note.** `PITCH.md` and `SERIES.md` both said this look decision "becomes D3".
D3 is the frame rate; the look is D5. Corrected in both files, this entry is the owner.

**Still open.** The accent's actual hex values, and whether the cast keeps `theme.ts`'s
existing paper fill or goes to a colder two-tone. That is the director's first spec, not a
brief decision.

---

## D6 · 2026-12-06 · owner · the series is PG

**Decision.** Every episode is rated **PG**, self-applied. No blood, no visible death, no
mutilation, no sexual content, no lingering on a body. The horror is dread and recognition,
which is what the format was already selling.

**Why.** The owner set the audience at general rather than narrow, and a rule-bound
Indonesian horror series that a family can watch in one room reaches a feed a 17+ cut
cannot. It also protects the cultural guardrail twice over: nothing in the series may need
shock to work.

**Overrides.** Any beat, script line or shot that needs gore to land. `SERIES.md`'s sample
episodes survive it unchanged — ep01's turn is a rusted key already on the wall, ep02's is a
jerrycan held out, ep03's is a sandal getting closer. Nothing in the three needs a wound.

**Relied on by.** Scriptwriter (`prompts/scriptwriter.md`), director (`prompts/director.md`),
and the review gate: a `must` note can cite PG, and no one can overrule it with "it needs to
be scarier".

---

## D7 · 2026-12-06 · owner · Bahasa only, Selasa and Jumat at 19.30 WIB, personal account

**Decision.** Three publication settings, closed on this date:

1. **Subtitles:** Bahasa Indonesia only, burned in. No English track, no bilingual captions.
2. **Slot:** two posts a week, **Selasa and Jumat, 19.30 WIB**, same hours both days.
3. **Account:** a **personal TikTok account we own and manage**. Handle still open (Q4).

**Why.** One language is the niche, and a burned-in second language changes the reading
speed of a 30-second cut. A fixed pair of evening slots is what makes "twice a week" a
schedule rather than an intention, and Saturday stays free to read the numbers. The account
starts personal because we own and manage it: no client, no agency, no transfer to reverse
if the series stops.

**What this changes.** `REQUIREMENTS.md` loses the commercial-sound-library option: a
personal account cannot use it, so music is a licence we buy or nothing at all — which
reinforces "no music for ep01". The safe-zone measurement still waits on the handle.

**Overrides.** `BRIEF.md`'s open rows for language, cadence and account; `REQUIREMENTS.md`'s
account row.

---

## D8 · 2026-12-06 · owner · thinking here, generation there, exchanged as PRs

**Decision.** The work splits in two:

- **This side** does the thinking: brief, script, look, shot list, review notes, delivery.
  Paid models, this machine.
- **The partner's side** does the generation: voice-over, build, render, on the machine
  whose specs he sent. He does not need this repo's tooling to review — he needs the files.

Every artefact crosses as a **pull request**: one stage, one branch, one PR. **A PR approval
by the owning role is the signature** the pipeline gates already ask for, and the reviewer is
always the other side. Nothing new enters the project without a `docs/proposals/*.md`
approved by PR first.

**Why.** The kit's gates are files, and a PR carries exactly the four things a gate needs in
one place: the file, the diff, the reviewer's note attached to a commit, and the signature.
It removes the two failure modes `COLLAB.md` warned about — "which file is latest" and prose
feedback drifting from the artefact — without adding a tool to either side.

**The order is not negotiable, and it is the one thing this split can get wrong.** Generation
happens in the middle of the pipeline, not at the end: **script freezes, then VO is measured,
then the shot list is signed, then the build.** So the PR sequence is fixed — script PR, VO
PR, shot list PR, build PR — and a shot list PR that arrives before the VO PR is rejected on
the artefact rule, not on taste. A PR that reorders those four is the only merge this project
refuses by default.

**What this changes.** `COLLAB.md`'s exchange table ("zip the brief and script, repo later")
is superseded: the repo is the interface from now on. `DIVISION.md`'s signature column is
executed as an approval, not a signature block. `HANDOVER.md` sends a branch, not a zip.

**Still open.** The partner's machine is not yet recorded anywhere in this repo
(`REQUIREMENTS.md` Tier 2 is the checklist it has to meet); the handle (Q4); and who signs the
cut when we disagree (Q10 — recommendation: the owner, with the objection recorded here).

---

## D9 · 2026-12-06 · owner · the generation side builds 2D at 24 fps, from one voice

**Decision.** The partner's workflow note (recorded in `shared/generation-machine.md`) is
accepted for hardware and rejected in four places, all of them decisions that already exist:

1. **2D, not 3D.** The build is Remotion + SVG/canvas layers in `scaffold/`. No three.js, no
   React Three Fiber, no `@remotion/three`, no rigs (D1 revisited, unchanged).
2. **24 fps, not 30** (D3). Their note's "1080×1920, 30 fps" becomes 1080×1920 at 24.
3. **One voice, chosen once** (D2). "Local scratch TTS now, cloud voice swapped in later
   without changing shot timing" is refused: a different engine returns a different duration
   for the same line, which re-times every shot list we own. Whatever is used for the first
   measured line is the series voice.
4. **Zero dialogue.** Their stage 2 says "jokes, beats, and character dialogue (~11 lines/ep)".
   The ceiling of 11 is right; the dialogue is not. 6–10 narrator lines plus one closing line,
   and no character ever speaks.

**Why.** These are not taste calls that a cost argument can outvote. Three of the four are
already recorded with reasoning, and the fourth — the voice swap — is the single failure mode
that would cost a full re-measure of the episode after the render looks finished.

**What this costs.** Nothing on the hardware; the RTX 3060 path, NVENC render flags, the
one-model-at-a-time discipline and the still gate all survive, and they are real savings.

**Overrides.** The partner's workflow note §1–§4 where they disagree with the list above.
Nothing in `BRIEF.md`, `SERIES.md` or the decision log changes.

**Still open.** Which *model* is the one voice. D11 settled the class (local, commercially
safe); this entry only refused the cloud swap. Kokoro and base Chatterbox are ruled out on
language grounds — see the D11 amendment — and the live shortlist is in
`shared/tts-options.md`.

---

## D10 · 2026-12-06 · owner · the account is @tqq.mov, the brand is TQQ

**Decision.** Handle **`@tqq.mov`**, display name **TQQ**. The `.mov` half is the movie-file
pun, and it is the one place the code-rendered nature of the work is in the name.

**Why.** It is short, it is ownable, it reads as a studio rather than a personal account,
and it survives the series changing — KAMPUNG KOSONG is what we are making, TQQ is who
makes it. A handle that encodes one series would have to be renamed at the second one.

**What this changes.** Q4 in `BRIEF.md` is closed: the handle string is no longer blank, so
the safe zones can finally be measured on the real account. `SAFE` in `theme.ts` stays
placeholder until that measurement happens, and then it stops being a placeholder.

---

## D11 · 2026-12-06 · owner · the voice is a local engine, one voice, chosen once

**Decision.** The series voice comes from a **local, commercially-safe TTS engine** on the
generation machine. No cloud TTS. Which model, and which voice, is chosen by ear on a
**listening test of Bahasa lines** and locked in `tools/voice.config.json` with a lock date,
before the first line of ep01 exists.

**Amended 2026-12-06, after the director's review — the first draft of this entry named the
wrong candidates.** It said Kokoro 82M or Chatterbox. `shared/tts-options.md` (checked against
each model's Hugging Face metadata) records that Kokoro's card lists **`en` only**, and that
Chatterbox's 23 languages include `ms` but **not `id`** — Malay is a different language with
different pronunciation, a stopgap and not a lock. Neither can read Bahasa Indonesia. The
candidate that survives is **`Qwen3-TTS` (Apache 2.0)**, the only one of the three with
published Indonesian finetunes (`alkhrzmy/qwen3-tts-0.6b-indonesian`; their quality was not
checked). The lock therefore waits on a five-line Bahasa listening test, not on one sentence
in an English voice.

**Why.** It costs nothing per line, has no quota and no rate limit, and the licence is safe
for a personal account that may carry ads later. D2 is unchanged and is the constraint that
matters: one voice for scratch and final, because a second engine gives the same line a
different duration and re-times every shot list.

**What this costs.** `tools/tts.py` speaks only to the cloud provider today, so a local
engine needs an adapter before the VO stage opens. Proposal `0002` is approved by this
entry; the adapter is one small PR, written by whoever holds the animator seat.

**Status, 2026-12-06 — still open, and now researched by the generation side.** D11 fixes the
engine class; it does not name a model. Stated as fact rather than as a decision: **the local
Bahasa Indonesia engine is under research by the generation side**, and the lock in
`tools/voice.config.json` waits on their **five-line Bahasa listening test**. The licence-checked
shortlist and the traps to skip live in `shared/tts-options.md`; nothing there is chosen yet.
Out on language: Kokoro (`en` only), base Chatterbox (`ms`, no `id`). Out on licence:
`facebook/mms-tts-ind`, the `F5-TTS-INDO-FINETUNE` family, Fish Speech checkpoints — all
non-commercial. Proposal `0002` holds the shape of the choice; the model and the voice id stay
the owner's, decided by ear.

**Overrides.** The "cloud voice swapped in later" line in the partner's note (already
refused in D9), and the open question Q5 in `BRIEF.md`.

---

## D12 · 2026-12-06 · owner · the generation machine is Windows 11

**Decision.** The generation machine runs **Windows 11**, so the build runs under **WSL2
(Ubuntu 22.04 or newer, glibc 2.35+)**. The repository is used from inside WSL, not from
Windows paths. Software encoding is the default (`npm run render`); hardware encoding is
attempted only if `npx remotion gpu --gl=angle` proves a usable device inside WSL, and
never with `--hardware-acceleration=required`.

**Why.** Remotion's supported floor is Linux glibc 2.35+ and macOS 15+. Windows is outside
it, and a build stage that starts on an unsupported host is where a week disappears. WSL2 is
the documented route and it satisfies the glibc floor; everything else on that machine
(5600G, 16 GB RAM, RTX 3060) already meets `REQUIRED.md` Tier 2.

**What this costs.** NVENC through WSL is not assumed. The slice renders on CPU in about a
minute according to the kit's own measurement, so a 30 s episode is minutes, not hours —
which a twice-weekly cadence can live with.

**Proof before the build PR.** The four commands from `REQUIRED.md` — `npm install`,
`npm run typecheck`, `npm run still`, `npm run render` — run inside WSL with their output
pasted into the PR. Until then "his machine can build it" is a claim.

**Overrides.** `shared/generation-machine.md`'s OS row, which was blank.

---

## D13 · 2026-12-06 · owner · work circulates on `ch<NN>/ep<NN>` branches

**Decision.** One integration branch per episode, `ch<NN>/ep<NN>`, and one short stage
branch per PR: `ch<NN>/ep<NN>-script`, `-vo`, `-shotlist`, `-build`. Pre-episode setup is
`ch00/setup`; a fix to a merged artefact is `fix/ch<NN>-ep<NN>-<topic>`; a proposal is
`proposal/<NNNN>-<slug>`. Written down in `WORKFLOW.md`, which is the page everyone follows.

**Why.** Branch naming was the one part of the method that was still only in chat. Without
it, two people produce two branches for one stage and the PR order stops meaning anything.

**Also settled here:** a chapter is a label (`chapter: ch01` in `script.json`), not a folder;
an episode is a folder under `projects/`; nothing is overwritten when a new episode starts,
and a dropped episode is marked abandoned rather than deleted.

**Overrides.** Nothing in `DIVISION.md`. Branch naming was simply missing, and `WORKFLOW.md`
is where it now lives.

---

## D14 · 2026-12-06 · owner · anyone may pitch a story; the studio pitch is never overwritten

**Decision.** Story ideas for upcoming chapters and episodes arrive as their own document, never
as an edit to the root `PITCH.md`. **Anyone may pitch** — owner, partner, scriptwriter, director
— by copying `PITCH-TEMPLATE.md` to `docs/pitches/ch<NN>-<slug>.md` (a chapter arc) or
`docs/pitches/ep<NN>-<slug>.md` (a single episode), on branch `pitch/<slug>`, and opening a PR
that targets `main`.

**Approved** means merged by the owner, with the director checking that it fits D5, PG and the
turn rule, and the producer checking scope. A pitch that needs a new cast member, a new set or a
new rule is not a pitch detail: it carries its own `DECISIONS.md` entry in the same PR.
**Rejected or parked** pitches stay in `docs/pitches/` as `Status: rejected` with the reason.
Nothing in that folder is ever deleted.

**Why.** `PITCH.md` is the locked studio and format pitch — the niche, the shape of the product,
the bets and how we find out if they are right. Story ideas change weekly; the format does not.
Sharing one file means every new idea edits a document a decision already froze, and the record
of *why the show exists* drifts with the first good idea anyone has.

**What this changes.** `WORKFLOW.md` gains a subsection on pitching, the chapter kick-off, and
when an episode's story is written. `PITCH-TEMPLATE.md` and `docs/pitches/` give the rule a
shape. `PITCH.md` gains a two-line pointer; its body is untouched.

**Overrides.** Nothing. A pitch is not a stage: an approved pitch enters production at Stage 0
like any other episode.
