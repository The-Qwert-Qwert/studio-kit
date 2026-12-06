# PITCH — TQQ Studio

Status: approved · Owner: producer · Written: 2026-12-06 (revised after review)
Creative side (series, cast, rules) is `SERIES.md`. This file is about the **niche** and
the **shape of the product**, not about a story.

> **Story pitches do not live here.** A chapter or episode idea goes in `docs/pitches/` from
> `PITCH-TEMPLATE.md`, on its own branch and its own PR (D14). This file is the locked studio
> and format pitch, and a pitch never edits it.

**Name:** TQQ Studio — short, ownable, and it matches the handle the collaboration already
runs under, so account, repo and work read as one thing from day one. Titles, watermark
and channel name inherit it.

---

## One paragraph

**TQQ Studio** makes Indonesian horror for the vertical feed: **portrait 1080×1920 at 24
fps, 30-second episodes, monochrome figures in a coloured world**, TikTok first. Two people, two posts a
week, and every frame generated from code — so the cost per finished second is low enough
that the cadence survives, and every episode can be re-rendered rather than rebuilt.

The constraint is the look. The look is the brand.

---

## The niche, in one sentence

**Indonesian-language horror told with faceless monochrome figures, in 30-second portrait
episodes built as a rule-bound series — TikTok first, and produced as code so two
people can hold a twice-weekly cadence.**

Four axes; the niche is the intersection, not any one of them:

| Axis | Our slot |
| --- | --- |
| Language + culture | Bahasa Indonesia, kampung and kos, real taboos — not translated Western horror |
| Visual language | monochrome figures, coloured world, one visible light source per frame |
| Format | **portrait 1080×1920 at 24 fps, 30 s (band 25–40), TikTok first**, 2 posts a week |
| Production | Remotion + SVG: every frame re-renderable from source, no drawing, no actors |

**A series, not a feed of one-offs.** Every episode tests one rule, and the rules
accumulate. That is the only retention device a 50-second video can carry.

---

## Why this shape and not the neighbouring ones

| Neighbour | What it costs them | What we do instead |
| --- | --- | --- |
| Live-action micro-drama | actors, locations, reshoot risk, likeness rights | vector figures; nothing to cast, nothing to strike |
| Jumpscare / screamer accounts | commodity, disposable account, no repeat audience | a rule the audience can quote back in the comments |
| Clip farms reposting film and TV | DMCA risk, zero ownership | every frame generated from source we own |
| Unmodified AI video assembly | indistinguishable from the feed, no series memory | auditable code pipeline, consistent cast and sets |
| Cartoon horror illustration channels | a drawing cost per minute that caps cadence | one artist-equivalent change re-renders a whole episode |

---

## Reference: what the neighbouring content looks like

These are **YouTube, long-form, a different surface from ours.** They are here for two
reasons only: to show what Indonesian horror animation already looks like to this
audience, and to keep us honest about craft. They are not a format recommendation.

Captured 2026-12-06, stills in `docs/refs/` (`SOURCES.md` has links and caveats):

| Channel | Look | Length | Views at capture |
| --- | --- | --- | --- |
| Naraksa Horror | flat cartoon, masked creature, red/white uppercase title | 11:48 | 176K |
| Mitos Sandekala | flat cartoon, chaptered myth | 10:02 | 332K |
| Bayangan Lilin | **silhouettes, one lit warm set** | 7:11 | 39K |
| Kisah Bayang | **silhouettes, blue night, coffin bearers** | 7:46 | 6 |
| Jeder Malam | **flat black figures, grey wall** | 6:19 | 85 |

Three useful readings, and nothing more:

1. **The genre and the language have appetite.** Six figures on one search page, and the
   cartoon tier holds six-figure views. Indonesian horror animation is not an unproven
   category — it is an unproven category *in our format*. That is the bet we are making,
   and it is a bet, not a certainty.
2. **The look is not a moat.** Three of the five are already monochrome silhouettes. The
   audience needs no education to read it — that is good — but "stickman horror" alone
   does not distinguish us from a channel that has been posting it for a year.
3. **The one that works lights its frame.** Bayangan Lilin (39K) puts a lamp, a window or a
   candle in shot, so black figures read as *watched from the dark*. Kisah Bayang and
   Jeder Malam are flat grey and read as cheap. Craft note, and it costs nothing to obey.

**What the reference does not tell us:** how any of this performs in portrait, in a swipe
feed, at 50 seconds. Nobody in that table is doing our format. The Shorts-style silhouette
accounts we saw in the same searches ("Siluet Malam" and similar, posting Parts) had their
view counts outside what I could read, so that comparison is open — it is the first thing
worth measuring properly, because it is the closest thing to a direct comparable we have.

---

## What we make

| | |
| --- | --- |
| Frame | portrait 1080×1920 at **24 fps** (D3) — a 30 s episode is 720 frames; subjects inside measured safe zones |
| Length | 30 s target, band 25–40 s, hard cap 45 s (D4); the exact value per episode lives in the brief |
| Surfaces | **TikTok first.** Same master to Reels and Shorts afterwards if it earns it |
| Cadence | 2 per week, same slots, so the rules accumulate |
| Words | zero dialogue; 6–10 narrator lines plus one closing line per episode |
| Second format | a 16:9 cut is **not** planned. If a second platform ever needs one, it is a re-render from the same source, decided then, not built now |

This matches the kit as it stands after D3 and D4: the scaffold is portrait with measured
safe zones at 24 fps, `VIDEO.durationInFrames` holds only the 15 s slice (360 frames), and
`EPISODE` in `scaffold/src/theme.ts` carries the 30 s target, band and cap. A component or
a document that states its own duration is a bug, not a preference.

---

## The moat, honestly stated

1. **Cost per finished second.** Vector plus code: a reframe or a lighting change is an
   edit, not a redraw. The illustration channels pay per minute.
2. **Re-cuttable catalogue.** Every episode re-renders for subtitles, other languages, other
   crops, and compilations — the asset that a second platform would need already exists.
3. **A rule system.** Monochrome figures, and identity is the prop they carry; props can
   change hands. That is a continuity engine, and it is the thing a viewer comments on.
4. **Cadence credibility.** Two a week is only possible if the pipeline is real, which is
   what all the gates in this kit are for.

None of this is secret. All of it is execution.

---

## What we will not do

- **No jumpscare farms.** A creaking-door scream is a commodity and the account that posts
  it is disposable.
- **No reposted footage.** Every frame is generated; no DMCA, no likeness, no location.
- **No unmodified AI video output.** Cheap, indistinguishable, no series memory.
- **No creature-of-the-week with no continuity.** A series needs a quotable rule.
- **No long-form build.** If long-form ever happens, it is a re-render of episodes that
  already work, not a second production running in parallel.

---

## How we find out if this is right

Four gates, each with a number that stops us or moves us. The thresholds are ours — I have
no verified TikTok benchmark for this category and will not quote one as if I did.

| Gate | When | What decides it |
| --- | --- | --- |
| G1 — the slice | after ep01's 15 s slice | a stranger who has not read the brief understands the turn in one watch |
| G2 — the hook | after 4 episodes | do people stay past the first 3 seconds; read the real retention curve in TikTok analytics, not from memory |
| G3 — the series | after 8 episodes | returning viewers, and whether comments quote a rule back at us |
| G4 — the second surface | after 8 episodes | does a Reels or Shorts posting of the same master change anything. If not, it stays TikTok-only |

---

## What is open, and who closes it

1. **The per-episode runtime inside the band** — 25, 30 or 40 s, decided by the measured
   voice-over, not before it.
2. **The look decision** — monochrome cast, coloured world, one light source per frame.
   It contradicts `BRIEF-TEMPLATE.md`'s "three tones plus one accent", so it is recorded as
   **D5** in `DECISIONS.md` before anyone blocks a frame (drafted as "D3", which is the
   frame rate).
3. **The narrator voice** — one voice for the whole run (D2). Nothing is timed until locked.
4. **Who owns which stage** — `DIVISION.md`; still open, and it should close before either
   of us builds a set.
5. **The account** — which TikTok handle, personal or business, and whether it lives under
   the TQQ Studio name from post one.

---

## Not in this document

No CPM, RPM or revenue estimate: none verified. No viewer numbers of ours: we have no
uploads. No claim about how 50-second portrait horror performs — the gates exist because
that number is unknown to both of us until we post.
