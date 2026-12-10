# Episode brief — ep01 "Kunci"

Owner: producer · Locked: **yes, except the runtime value and the publish date** · Date: 2026-12-06
Series scope is `BRIEF.md` (locked). This file is the only place an episode's own numbers live.

| Decision | Value |
| --- | --- |
| Episode / chapter | `ep01` / `ch01` — **"Kunci"** (the key ring) |
| Target runtime | **33.000 s** — 792 frames @ 24 fps (D4: band 25–40 s, hard cap 45 s). Measured VO speech total: **26.400 s** across 8 lines (L01–L08, `audio/manifest.json`, `vo-status.py` 8/8, 0 remaining). The remaining 6.600 s is inter-shot silence and holds. Filled in from the measured audio before the shot list opened, not chosen in advance |
| Story job | Test **rule 1** and hand Iyan his second prop: answering by object is how you become the object. The audience should finish able to say the rule back in one sentence |
| Cast on screen | **Iyan** (torch, then the key ring) and ***yang bawa sapu*** (broom). Two figures, nobody else. No other name may appear in the script |
| Sets | **road in front of the house** (arrival, night) and **back room** (the rows of objects, the turn). Two of the five; the gang, warung and front room are not built for this episode |
| Lines | **6–10 narrator lines plus one flat closing line.** Narrator only, off-screen. Zero dialogue, zero on-screen speech |
| Accent prop | the episode's object is **the key ring**. Per frame, the accent is the light that makes it readable (D5). The torch is the light source in the road set |
| Publish slot | the first **Selasa 19.30 WIB** after the slice passes G1 (D7). Date is set at delivery, not here |

## The turn, stated

The neighbour leans the broom across the back room's door, bristles down, handle level — a
warning, no words. Iyan lifts it aside, because he wants to know what he inherited. The room
holds rows of objects, all in use, all still warm.

**Turn:** his own key is already hanging on the wall, on a nail, third from the left, and it
has been there long enough to rust.

## Constraints

For the scriptwriter:

- **PG (D6).** No blood, no wound, no body, no death shown. The scare is a warm room and an
  object that should not be there. Nothing may be described that a family cannot watch.
- **One idea, one shift.** The want is "what did I inherit", the obstacle is a warning he
  cannot read, the escalation is the room, the turn is the key on the nail. Do not add a
  second rule.
- **Language:** Bahasa Indonesia, one narrator, third person past tense, plain register. No
  "kamu", no rhetorical question, no moral in the closing line.
- **The narrator names people by what they carry**, never by name. Iyan is the one exception
  (he still has a self); the neighbour is *yang bawa sapu*.
- Timecodes are **provisional** until the VO is measured, and must be labelled so.
- Nothing that needs a set outside the two above, and nothing that needs a character action
  outside the eight the kit has (idle, turn, reach, sit, walk, look, and the two lift/set-down
  variants) — the animator builds only what exists.
- Do not write the key's position as a shot direction ("close on the nail"): position is the
  director's, the fact is yours.

For the animator (later stages, not now):

- Nothing is built before the script is frozen and the shot list is signed.
- `Character.tsx`'s `mouthOpen` envelope is unused in this format (no dialogue, narration
  never moves a mouth) — remove it or document it as unused, but never wire it.

## Done means

- `projects/ep01/script.json` written, **frozen by the director**, valid against
  `shared/script.schema.json` (`npm run verify` passes, `check-names` clean).
- VO generated once per line, durations measured, total inside the D4 band, and the measured
  total written into the runtime row above.
- Shot list signed by the director, passing `tools/check-shotlist.py` with a signature.
- Render reviewed with frame-referenced notes, no `must` items open, PG respected.
