# BRIEF — KAMPUNG KOSONG

Status: **draft — four owner answers block the lock** · Owner: producer · Last updated: 2026-12-06
Derived from `PITCH.md` (approved) and `SERIES.md`. Nothing here is new: every value is
either already decided in `DECISIONS.md` or listed under "Open questions".

Locked means: changing it needs a line in `DECISIONS.md` and the owner's word.
Everything not locked is still a question, and belongs in "Open questions".

## Locked

| Decision | Value |
| --- | --- |
| Series name | **KAMPUNG KOSONG** (from `SERIES.md`; alternates on record: `KOSONG`, `YANG BAWA ARIT`, `TIGA ATURAN` — owner may swap, costs one line here) |
| Studio | **TQQ Studio** — account, repo and watermark read as one thing (`PITCH.md`) |
| Niche | Indonesian-language horror told with faceless monochrome figures, in 30-second portrait episodes built as a rule-bound series — TikTok first, produced as code so two people can hold a twice-weekly cadence |
| Audience | Bahasa Indonesia speakers. **Age band and viewing moment: open** (Q1) |
| Language | On screen and in VO: **Bahasa Indonesia**. Subtitles burned in: open (Q2). Docs, code, variable names and commit messages: English |
| Format | vertical 1080×1920 at **24 fps** (D3), **30 s target, band 25–40 s, hard cap 45 s** (D4). Per-episode value lives in the episode brief |
| Cadence | **2 posts per week** (`PITCH.md`). Day and time slot: open (Q3) |
| Platform + account | **TikTok first**; same master to Reels/Shorts only after G4. Handle, and personal vs business: open (Q4) |
| Technique | 2D, code-rendered — Remotion + SVG/canvas layers, re-renderable from source (D1). three.js, R3F, 3D rigs and camera rigs are out of scope |
| Voice | **One narrator, one voice, locked in `tools/voice.config.json` before the first line** (D2). Which voice: open (Q5) |
| Words | **Zero dialogue.** 6–10 narrator lines plus one flat closing line per episode, ~60–90 words of Bahasa. No character ever speaks, and the narrator names people by the object they carry |
| Look | **Monochrome cast (ink line, paper fill, no hue), coloured low-saturation world, one visible light source per frame, one accent per frame — and the accent is the light itself** (D5). Colour never touches a person; the single exception is the season's last shot |
| Cast | Six recurring figures plus Iyan, fixed here before anyone writes (table below) |
| Sets | Five, reused every episode: gang, warung, house front room, back room, road/well (`SERIES.md`) |
| Sound | Room tone, crickets, a distant motorbike, a gate; music sparse and non-melodic, no gamelan shorthand. Music licence: open (Q6) |
| Budget | **Open** (Q7): TTS quota, music licence, paid assets — nothing may be spent before this line has a number |

## Cast

| On screen | Prop | Flaw | Function |
| --- | --- | --- | --- |
| **Iyan** — late twenties, returns to the family house | torch (*senter*), then a key ring (*kunci*) that is not his | he tidies what does not belong to him | audience POV; his prop accretes one item per episode |
| *yang bawa sapu* | broom (*sapu lidi*) | sweeps at night, which is not done | the rule-giver; the only one who warns him |
| *yang bawa jerigen* | jerrycan | fetches water from a well dry for years | shows what rule 2 costs |
| *yang bawa arit* | sickle | cuts grass that does not grow | comes when a prop changes hands |
| *anak kecil dengan kelereng* | marbles | counts out loud | the count is always one more than the people present |
| *ibu dengan keranjang* | basket | offers food that is already eaten | the kindness that is a trap |

Two personal names exist in the whole series: Iyan's, and the season finale's new tenant.
Everything else is named by prop. `tools/check-names.py` enforces this at build time.

## Story before we write

Series-level, from `SERIES.md`:

- **The want** — Iyan wants what he inherited: the house, the key ring, the right to be
  here. In the first three seconds: a man with a key at a dark door.
- **The obstacle** — the kampung's three rules, none of them explained to him, all of
  them broken by ordinary courtesy. Tidying, answering, picking something up.
- **The turn** — identity *is* the prop. Every episode ends on recognition: whose object
  that was. Not a jumpscare, not a creature.
- **Why someone stops scrolling** — a faceless figure is already wrong at 00:00.500, and
  the object in its hand is legible at thumbnail size.

Per episode these are restated with a turn in `projects/<slug>/brief.md`; the series brief
does not carry an episode's story.

## Open questions

Blocking the lock — the owner answers these, and nothing below the fourth line is planned
work until it does:

- [ ] **Q1 · Audience.** Age band, and the moment they watch (commute, night, queue).
      Recommendation: 18–34, night scroll, headphones on. Cost of guessing wrong: a hook
      written for the wrong silence — this series needs the sound, and a commute viewer
      has none.
- [ ] **Q2 · Subtitles.** Bahasa only, or Bahasa plus English. Recommendation: Bahasa
      burned in first; English only if G2 shows reach is being lost to a language wall.
      Cost of guessing wrong: burned-in text cannot be un-burned without a re-render —
      cheap here, but it fixes the caption style early.
- [ ] **Q3 · Slot.** Which two days, and what hour (WIB). Recommendation: fixed pair,
      same hours, written here so the cadence is a schedule and not an intention.
      Cost of guessing wrong: none in craft, but G2 and G3 read retention per slot.
- [ ] **Q4 · Account.** Handle, and personal vs business account. This decides the
      safe-zone measurement (`scaffold/src/theme.ts` `SAFE`) and whether the account can
      use the commercial sound library. Cannot be measured before it exists.
- [ ] **Q5 · Voice.** Which voice, and narrator gender (D2 fixes one voice, not which).
      Recommendation: pick from `shared/tts-options.md`, lock in
      `tools/voice.config.json`, then measure. Cost of guessing: every shot list re-times.
- [ ] **Q6 · Music.** Licensed library, or none until licensed. Recommendation: none for
      ep01 — room tone only, which is also the format's strongest instrument. Cost: a
      licence signed for a cut that does not need it.
- [ ] **Q7 · Budget.** A number for TTS quota and any paid asset, or "zero by default".
- [ ] **Q8 · Split.** Which `COLLAB.md` split the partner owns (A Commissioner, B
      Co-writer, C Director, D Two studios). Reversible at any time — it decides who
      signs, not who is allowed to work.
- [ ] **Q9 · Episode-1 scope.** How many of the five sets are built before the slice is
      approved. Recommendation: two (back room, road) — ep01's turn happens in both.
- [ ] **Q10 · Final sign-off.** Who signs the cut when the owner and the director
      disagree. Recommendation: the owner, with the director's objection recorded in
      `DECISIONS.md` rather than dropped.
- [ ] **Q11 · Roles on this machine.** `DIVISION.md` has empty role slots. Proposed
      mapping (needs the owner's word, not assumed): producer = lead, plus one agent each
      for scriptwriter, director, animator.
- [ ] **Q12 · 16:9.** Vertical only, or a Shorts cut later. Recommendation: vertical only
      until G4, and then a re-render, not a second production.

## Non-negotiables

- Nothing is rendered for an episode whose script is not frozen.
- Nothing is built for a shot list the director has not signed.
- No character name enters a document before it is in the cast table above.
- Every published cut passes the safe-zone check on a real upload first — `SAFE` is
  placeholder numbers until then, and a placeholder is not a measurement.
- **Cultural guardrail:** no azan, no Quran recitation, no prayer imagery, no house of
  worship as a scare device. Atmosphere from the kampung, never from someone's faith.
  Anything that reads as mocking a real belief is cut without discussion.
- Colour never touches a person, except once, in the season's last shot.
- Voice-over is generated once per line and committed. Never re-request a line that exists.
