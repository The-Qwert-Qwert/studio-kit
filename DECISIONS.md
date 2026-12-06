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

**Still open.** Which engine is the one voice: a local model (Kokoro / Chatterbox, free,
Apache/MIT, no quota) or the cloud engine `tools/tts.py` already targets. Proposal
`docs/proposals/0002` puts the choice on the record; it is the owner's to make by listening to
one line, before any VO is generated.
