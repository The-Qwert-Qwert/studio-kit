# PITCH — TQQ Studio

Status: draft for review · Owner: producer · Written: 2026-12-06
Supersedes nothing. The creative side (series, cast, rules) is `SERIES.md`.

**Name:** TQQ Studio. Short, ownable, and it matches the handle the collaboration already
runs under, so the account, the repo and the work all read as one thing from day one.
Titles, watermarks and the channel name inherit it; nothing else in the kit changes.

I wrote the wrong document first: a story pitch. This one is about the **niche** — what
this two-person studio is for, who is already standing in it, and which part of it is
actually free.

---

## One paragraph

A two-person studio — **TQQ Studio** — that makes **Indonesian-language animated horror in
a monochrome vector style**, at a runtime long enough to earn real watch time, published
often enough to build a series identity — and built as code, so a minute of finished
episode costs a fraction of what the same minute costs anyone drawing it by hand.

Not a content idea. A production position: the output is cheap per minute at a quality
that competes, and the constraint that makes it cheap is also the look.

---

## The niche, in one sentence

**Indonesian horror told with faceless silhouette figures, at 8–20 minutes, released as
a rule-bound series rather than a myth-of-the-week — produced code-first so the
catalogue is re-cuttable and the cadence is survivable by two people.**

Four axes, and the niche is the intersection, not any one of them:

| Axis | Our slot |
| --- | --- |
| Language + culture | Bahasa Indonesia, kampung and kos, actual taboos — not translated Western horror |
| Visual language | monochrome figures, coloured world, one visible light source per frame |
| Format | chaptered episodes long enough to hold a session (this is the contested decision — see below) |
| Production | Remotion + SVG: every frame re-renderable from source, no drawing, no actors |

---

## What is actually there — measured, not assumed

Read off YouTube (Indonesian locale) on 2026-12-06: one search page per query, plus
metadata for the specific videos below. **This is a sample, not a census** — but it is
consistent enough to plan against. Stills: `docs/refs/reference-sheet.png`, one per row
below.

### The established tier — long-form, cartoon-style, real audiences

| Channel | Shape | Evidence |
| --- | --- | --- |
| Naraksa Horror | 11–12 min episodes, one recurring family, threat per episode | 176K views on an 11-day-old upload; 166K on another; posting every 4–12 days |
| Mitos Sandekala | 10 min chaptered "myth" episodes (chapter markers in the description) | 332K and 487K on recent uploads |
| Hadi Art Tv | 11 min to 59 min "full movie" compilations | 875K, 1.29M, 801K |
| Frekuensi Remang | 11.5 min, single-story episodes | 540K, 5 days old |
| Arkana Animation, Dhito, ELZA, TORNADO | 16 min to 1 h 49 | 593K / 157K / 224K / 3.2M |

Nobody in this tier is a silhouette studio. They are flat cartoon: a creature with a
white mask and red eyes on the thumbnail, bold uppercase red-and-white titles, high
contrast. They are also, visibly, drawing every frame.

### The silhouette tier — our look, mostly without traction

| Channel | Shape | Evidence |
| --- | --- | --- |
| Bayangan Lilin | 7 min, single myth, silhouette figures, one lamp-lit warm set | 39K, 28K, 16K, 9K across four uploads |
| Kisah Bayang | 8 min, "STORY 1 / STORY 2" numbered, blue night palette, silhouettes carrying a coffin | 6 views and 73 views |
| Jeder Malam | 6 min, flat black figures, grey wall, pocong at a window | 85 views |
| "Siluet Malam", "Siluet" series on Shorts | serialized Parts (KOS BU HANTU Pt 2–3, POS RONDA BERHANTU) | views not captured |

**So the look is not empty, and it is not a moat.** Three channels are already doing
monochrome silhouette Indonesian horror, and two of them are getting double-digit views
on 8-minute episodes. Bayangan Lilin is the one that works, and it works at 39K — a
tenth of the cartoon tier, at the same length.

---

## What I read from that (interpretation, not fact)

1. **The audience is not rejecting the look.** Bayangan Lilin gets 39K with the same
   silhouette language. The format, not the style, is what fails: 7–8 minute single-myth
   episodes in 16:9 have no series identity, and nothing for the algorithm to chain.
2. **The winners sell a *series*, not an episode.** Naraksa has a family and a rule per
   episode; Mitos Sandekala names the myth in the title and chapters the episode; Hadi
   Art Tv sells "full movie" runtime. Chapter markers and named recurring casts are
   retention devices, and they are free.
3. **The one that works does one thing the others don't:** a single visible light source
   in a warm set. Bayangan Lilin's frames have a lamp, a window, a candle — the figures
   are black against light, so the silhouette reads as *being watched from the dark*
   instead of as a flat sticker. Kisah Bayang and Jeder Malam are flat grey and read as
   cheap.
4. **Silhouette is therefore not the pitch. Silhouette at 12 minutes, twice a week, is.**

---

## What that forces on the plan — the decision I need from you

The kit is currently built for **45–60 s vertical** episodes. The evidence above points
the other way: the money, the retention and the series-identity mechanics are all in
**8–20 minute chaptered horizontal episodes**, and the vertical silhouette crowd is
thin on traction.

| | Vertical 45–60 s | Horizontal 8–20 min chaptered |
| --- | --- | --- |
| Audience evidence | present, traction unclear | 176K–1.3M on recent uploads |
| Ad worth | low per view | higher, and compilable |
| Cost per episode here | 5 sets, 6 figures, one slice | same sets, 4–6× the shot count |
| Two-person cadence | comfortable | only if the pipeline is code-first |
| What makes it survivable | short runtime | chapter markers + recurring cast + a rule per episode |

**My recommendation:** horizontal, 8–12 minutes, chaptered, 1 per week initially — with
the vertical 45–60 s cut of the same episode's strongest scene posted as the trailer for
it. Same assets, two surfaces, one build. That keeps the cheap vertical test and stops us
competing with the amateurs in the only place they post.

If you'd rather stay vertical-only, that is a legitimate choice, but it means competing
with Kisah Bayang on a field where 6 views is the current answer, and the pitch has to
argue a different advantage than runtime.

---

## What we will not do

- **No jumpscare farms.** A creaking-door scream video is a commodity, and the account
  that posts it is disposable.
- **No reposted or re-uploaded footage.** Every frame is generated. That is why DMCA
  strikes, actor likeness and location permissions never enter the plan.
- **No assembling unmodified AI video output.** Cheap to make, indistinguishable from the
  feed, no repeat audience. Code-rendered vectors are auditable; a prompt is not.
- **No creature-of-the-week with no continuity.** A series needs a rule the audience can
  quote back at us in the comments — that is the cheapest retention we will ever get.

---

## The moat, honestly stated

1. **Cost per finished minute.** Vector + code means one artist can change a whole
   episode's framing in an afternoon; the cartoon tier pays a drawing cost for that.
2. **Re-cuttable catalogue.** Every episode re-renders in other languages, other aspect
   ratios, and as compilations — the exact product the leaders already sell as "full
   movie", without a second production.
3. **A rule system.** Neighbours are their props; props can change hands. That is a
   continuity engine a myth-of-the-week channel cannot copy cheaply.
4. **Cadence credibility.** Two a week at first, then weekly long-form, is only possible
   if the pipeline is real. The kit's gates exist to keep that promise honest.

None of that is a secret. All of it is execution.

---

## How we find out if this is right — the measurement gates

Not a business plan. Four checkpoints, each with a number that stops us or moves us:

| Gate | When | What decides it |
| --- | --- | --- |
| G1 — the slice | after ep01's 15 s slice | does a stranger who has not read the brief understand the turn in one watch |
| G2 — first publish | after 4 episodes | average view duration ≥ 35% on an 8-min episode (below that, the format is wrong, not the marketing) |
| G3 — repeat audience | after 8 episodes | returning-viewer share, and whether comments quote a rule back at us |
| G4 — the format call | after 8 episodes | if vertical outperforms horizontal on the same assets, merge back to vertical-only |

Thresholds are ours to set, not industry standards. They are written here so that a
disappointing number has a defined meaning instead of a mood.

---

## What the partner decides, in order

1. **Format** — horizontal chaptered, vertical short, or both from one build (my
   recommendation). Everything else depends on this.
2. **Runtime** — 8, 12 or 20 minutes per episode. It sets the shot count and the build
   cost of every episode after it.
3. **Who owns which stage** — see `DIVISION.md`; the split is still open, and it should
   close before either of us builds a set.
4. **The look decision** — monochrome cast, coloured world, one light source per frame.
   It contradicts `BRIEF-TEMPLATE.md`'s "three tones plus one accent", so it becomes D3 in
   `DECISIONS.md` before anyone blocks a frame.
5. **The narrator voice** — one voice for the whole run (D2). Nothing is timed until it
   is locked.

---

## Not in this document

No audience numbers of ours — we have no uploads. No CPM or revenue estimate: I have no
verified figure for Indonesian horror animation RPM and will not invent one. No
competitor's subscriber counts or cadence beyond what the upload dates show. The four
gates above are the honest substitute for a forecast.

**Open question I cannot answer from outside:** whether any of these channels are
monetised, and at what RPM. That is worth asking a partner who already publishes, or
measuring from MCN/publisher disclosures — not guessing here.
