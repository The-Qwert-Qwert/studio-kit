# BRIEF — KAMPUNG KOSONG

Status: **locked** · Owner: producer · Last updated: 2026-12-06
Derived from `PITCH.md` (approved) and `SERIES.md`. Nothing here is new: every value is
either already decided in `DECISIONS.md` or a question the owner answered on 2026-12-06.

Locked means: changing it needs a line in `DECISIONS.md` and the owner's word.
Everything not locked is still a question, and belongs in "Open questions".

## Locked

| Decision | Value |
| --- | --- |
| Series name | **KAMPUNG KOSONG** (from `SERIES.md`; alternates on record: `KOSONG`, `YANG BAWA ARIT`, `TIGA ATURAN` — owner may swap, costs one line here) |
| Studio | **TQQ Studio** — account, repo and watermark read as one thing (`PITCH.md`) |
| Niche | Indonesian-language horror told with faceless monochrome figures, in 30-second portrait episodes built as a rule-bound series — TikTok first, produced as code so two people can hold a twice-weekly cadence |
| Audience | **General audience, content rated PG** (D6). Dread, not gore: no blood, no visible death, nothing a young teenager should not watch. No narrower age band, because the rating was chosen instead. Assumed viewing moment: night, headphones; that is a producer default, not a measurement (Q1) |
| Language | On screen, in the VO and in subtitles: **Bahasa Indonesia only** — no English burn-in. Docs, code, variable names and commit messages: English |
| Format | vertical 1080×1920 at **24 fps** (D3), **30 s target, band 25–40 s, hard cap 45 s** (D4). Per-episode value lives in the episode brief |
| Rating | **PG** (D6) — self-applied, and it is a constraint on staging, not a label added at the end |
| Cadence | **2 posts per week: Selasa and Jumat, 19.30 WIB** (producer default; one word from the owner changes it). Three to four days apart, one evening peak, Saturday left free to read the numbers |
| Platform + account | **TikTok first**, on a **personal account we own and manage**: handle **`@tqq.mov`**, display name **TQQ** (D10). Same master to Reels/Shorts only after G4. A personal account has no commercial sound library, so music is licensed or absent (Q6) |
| Technique | 2D, code-rendered — Remotion + SVG/canvas layers, re-renderable from source (D1). three.js, R3F, 3D rigs and camera rigs are out of scope |
| Voice | **One narrator, one voice, from a local engine** — Kokoro 82M or Chatterbox, chosen by ear on one sentence and locked in `tools/voice.config.json` before the first line (D2, D11) |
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

The lock does not wait on these. Each is either deferred with a cost written next to it, or
an owner choice that changes nothing downstream until its stage opens.

Closed on 2026-12-06: **Q1** rating (PG, D6) · **Q2** subtitles (Bahasa only) · **Q3** slot
(Selasa and Jumat, 19.30 WIB) · **Q4** account type (personal, ours).

- [ ] **Q1 · The viewing moment.** PG fixes who may watch; it does not fix when. Working
      assumption: night scroll, headphones, 19.30 slot. Only the owner can confirm it, and
      it matters because this format needs sound — a silent commute viewer loses the turn.
- **Q4 closed** (D10): handle `@tqq.mov`, display name TQQ. The safe-zone measurement is now
  possible and still pending — `SAFE` stays placeholder until it is done on the real account.
- **Q5 closed** (D11): local engine, one voice. Which local model, and which voice, is chosen
  by ear and locked in `tools/voice.config.json` before the first line.
- [ ] **Q6 · Music.** Personal account means no commercial sound library. Recommendation:
      none for ep01 — room tone and crickets only, which is also the format's strongest
      instrument. Cost: a licence bought for a cut that does not need it.
- [ ] **Q7 · Budget.** A number for any paid asset, or "zero by default". There is no TTS
      quota to fund any more: the voice is local (D11).
- **Q8 closed** (D8): **split E — think here, build there.** The partner owns generation
      (VO, build, render); this side owns brief, script, look, shot list, review, delivery.
- [ ] **Q9 · Episode-1 set scope.** How many of the five sets are built before the slice is
      approved. Recommendation: two (back room, road) — ep01's turn happens in both.
- [ ] **Q10 · Final sign-off.** Who signs the cut when the owner and the director disagree.
      Recommendation: the owner, with the director's objection recorded in `DECISIONS.md`
      rather than dropped.
- [ ] **Q11 · Animator.** Kade (director) and Lior (scriptwriter) are in the channel; the
      animator's seat is still empty. Nothing past stage 4 can be assigned until it is filled.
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
- **PG (D6):** no blood, no visible death, no mutilation, no sexual content, no lingering
  on a body. The scare is a wrong object in a warm room, not a wound. A beat that needs
  gore to land is a beat that is not staged well enough.
- Colour never touches a person, except once, in the season's last shot.
- Voice-over is generated once per line and committed. Never re-request a line that exists.
