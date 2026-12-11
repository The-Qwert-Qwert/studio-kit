# Shot List & Visual Treatment — KAMPUNG KOSONG ep01 "Kunci"

- **Owner:** Director (`Kade`)
- **Status:** **SIGNED** — Director (`Kade`), `2026-12-10` (`signedBy: "Kade"`, `signedOn: "2026-12-10"` in `shotlist.json`; signed for iteration 1 per owner instruction, open on PR #8 for `@sooyoungie` buildability review before merge into `ch01/ep01`)
- **Date:** 2026-12-10
- **Source artefacts:**
  - Frozen script: `projects/ep01/script.json` + `projects/ep01/script.md` (director freeze `608d2d9`, 8 lines, 57 words)
  - Measured voice-over: `projects/ep01/audio/manifest.json` (`neugi-com/swarai` / `swarai`, 8 `.wav` files, `26.400 s` speech)
  - Look contract: `shared/style-guide.md` + `scaffold/src/theme.ts` (D5)
- **Format:** `1080×1920`, `24 fps` (D3), **`33.000 s` exact (`792 frames`)** — inside the D4 `25–40 s` band (`30 s` target, `45 s` hard cap), giving `6.600 s` of structural silence around `26.400 s` of measured speech.

---

## 1. Stage 3 VO Audition Record (Director Sign-off — Iteration 1)

All eight committed files (`L01.wav`–`L08.wav`) were auditioned by ear on `2026-12-10`. Per the owner's iteration-1 call, Stage 3 VO is **signed off as-is** without re-recording (preserving D2 measured timing). Notes logged honestly for ep02 calibration:

| Line | Measured (s) | Ceil @ 24 fps | WPM | Director ear note |
| --- | ---: | ---: | ---: | --- |
| `L01` | 4.560 | 110 f | 105.3 | Pass. Calm witness register, clean diction (*almarhumah neneknya*), natural breath after *malam*. |
| `L02` | 4.640 | 112 f | 129.3 | Pass. Consistent voice and phrasing across *menyandarkan sapunya melintang*. |
| `L03` | 2.720 | 66 f | 176.5 | Pass with note. Noticeably brisker with a slight rising inflection on *itu*; cushioned in `S03` with `0.750 s` of pre-line silence. |
| `L04` | 2.320 | 56 f | 129.3 | Pass. Dry, grounded witness drop on *barang warga*. |
| `L05` | 3.280 | 79 f | 109.8 | Pass. Clean two-beat pause between both sentences; eerie without theatricality. |
| `L06` | 4.320 | 104 f | 138.9 | Pass for iteration 1 (flagged). Slight syllable swallow on *kuncinya* (reads close to *kunya*); covered in ep01 by burned-in Bahasa subtitles and the `S07` key insert. Watch on ep02. |
| `L07` | 1.440 | 35 f | 83.3 | Pass. Stark, slow, flat delivery; ideal for the turn beat. |
| `L08` | 3.120 | 75 f | 153.8 | Pass with note. Slightly brisker and more emphatic contour on *barang, bukan nama* than the pure flat register; anchored in `S08` with `0.375 s` pre-silence and `0.505 s` stillness hold. |

---

## 2. Visual Treatment

1. **Look & Palette (D5):** Strictly achromatic monochrome cast (`PALETTE.cast.ink` `#0d0d0d`, `PALETTE.cast.paper` `#dedede`, zero hue, zero facial features) placed inside a low-saturation nocturnal kampung world (`world.deep` `#121b22`, `world.mid` `#293733`, `world.surface` `#43382e`). Every shot contains **exactly one visible light source** inside the `1080×1920` frame (`PALETTE.accent` `#e0a143`): Iyan's handheld torch on `road` (`S01`), and the single hanging tungsten bulb inside `back_room` (`S02`–`S08`). `light-spill` renders strictly at `z 1` behind `character` (`z 2`) so amber hue never touches a single cast pixel.
2. **Character Movement:** Restrained silhouette grammar drawn strictly from the locked 8-action kit (`walk`, `set_down`, `lift`, `idle`, `reach`, `turn`). No facial acting, no lip-sync (`mouthOpen` unused), and no idle fidgeting beyond the subtle `Character.tsx` breath. Identity reads at 2 cm phone width through held props: Iyan carries his torch (lit in `S01`, switched off once inside `back_room`) and his grandmother's key ring; *yang bawa sapu* carries the *sapu lidi*.
3. **Camera Grammar:** Locked frame on seven of eight shots (wide isolates, medium carries action, insert carries detail, close carries feeling). One motivated layer-stack scale push (`1.00 → 1.05` across `S06`) draws the eye along the wall rail from nails one and two to the third nail from the left as `L06` names it; nothing else moves.
4. **Pacing & Frame Arithmetic:** Every shot duration is an exact multiple of `0.250 s` (`6 frames` at 24 fps), so per-shot frame counts sum to **`792 frames` (`33.000 s`) with zero rounding drift**, absorbing the 3-frame per-line speech rounding delta inside deliberate silence. The narrator always arrives late — image establishes the beat before speech begins — and every `.wav` finishes strictly inside its own shot with room tone on both sides.
5. **Turn & PG Guardrail (D6):** Zero gore, zero jumpscare, zero religious imagery or audio. The dread is domestic recognition: a warm room full of lived-in objects, and Iyan's own key already hanging on the third nail long enough to rust.

---

## 3. Shot Table

All timecodes are `MM:SS.mmm` at `24 fps`. Subtitle cues are burned-in Bahasa Indonesia only (D7), strictly inside each shot's `<Sequence>`, matching the frozen `script.json` text verbatim.

| ID | In – Out (Frames) | Dur | Set | Framing | Layers (back → front) | Action | Light Source | Accent Prop | Audio In → Wav End | Sub In – Out | Line (Bahasa, verbatim) | Intent |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **S01** | `00:00.000–00:05.500` (`0–131`, 132 f) | 5.500 s | `road` | `wide` | `bg`, `set`, `light-spill`, `character`, `prop`, `light-source`, `subtitle` | `walk` | `torch` | `torch` | `00:00.500 → 00:05.060` | `00:00.500–00:05.000` | `L01`: *"Iyan pulang malam untuk mengambil peninggalan almarhumah neneknya."* | Isolate Iyan on the wet kampung road at night; torch cone finds the wooden gate while `L01` states his want. |
| **S02** | `00:05.500–00:11.000` (`132–263`, 132 f) | 5.500 s | `back_room` | `wide` | `bg`, `set`, `light-spill`, `character`, `prop`, `light-source`, `subtitle` | `set_down` | `hangingLamp` | `broom` | `00:05.875 → 00:10.515` | `00:05.875–00:10.500` | `L02`: *"Yang bawa sapu menyandarkan sapunya melintang di pintu kamar belakang."* | Block the back-room doorway with the wordless warning: *yang bawa sapu* leans the broom bristles-down, handle level, and walks off-frame without turning back. |
| **S03** | `00:11.000–00:15.000` (`264–359`, 96 f) | 4.000 s | `back_room` | `medium` | `bg`, `set`, `light-spill`, `character`, `prop`, `light-source`, `subtitle` | `lift` | `hangingLamp` | `broom` | `00:11.750 → 00:14.470` | `00:11.750–00:14.500` | `L03`: *"Ia tidak tahu arti sapu di pintu itu."* | Carry Iyan's choice: in `0.750 s` of silence he lifts the broom aside and sets it clear of the jamb, then `L03` lands late as he crosses the threshold. |
| **S04** | `00:15.000–00:18.000` (`360–431`, 72 f) | 3.000 s | `back_room` | `wide` | `bg`, `set`, `light-spill`, `character`, `prop`, `light-source`, `subtitle` | `idle` | `hangingLamp` | `null` | `00:15.375 → 00:17.695` | `00:15.375–00:17.625` | `L04`: *"Kamar itu penuh barang warga."* | Reveal the room's wrongness in one still frame: Iyan halts near the dark doorway while rows of villagers' everyday objects line the table and shelves under the single lamp. |
| **S05** | `00:18.000–00:21.750` (`432–521`, 90 f) | 3.750 s | `back_room` | `medium` | `bg`, `set`, `light-spill`, `character`, `prop`, `light-source`, `subtitle` | `reach` | `hangingLamp` | `null` | `00:18.250 → 00:21.530` | `00:18.250–00:21.500` | `L05`: *"Semuanya masih dipakai. Semuanya masih hangat."* | Escalate from clutter to dread: Iyan reaches toward the lived-in objects on the wooden table and halts short of touching them as `L05` states they are still warm. |
| **S06** | `00:21.750–00:26.500` (`522–635`, 114 f) | 4.750 s | `back_room` | `medium` | `bg`, `set`, `light-spill`, `character`, `prop`, `light-source`, `subtitle` | `turn` | `hangingLamp` | `key_ring` | `00:22.000 → 00:26.320` | `00:22.000–00:26.250` | `L06`: *"Di dinding, di paku ketiga dari kiri, tergantung kuncinya sendiri."* | Set up recognition: Iyan turns from the table to the wall rail while a slow motivated push (`1.00 → 1.05`) guides the eye across nails one and two to his own key on the third nail. |
| **S07** | `00:26.500–00:29.000` (`636–695`, 60 f) | 2.500 s | `back_room` | `insert` | `bg`, `set`, `light-spill`, `prop`, `light-source`, `subtitle` | `null` | `hangingLamp` | `rusted_key` | `00:26.875 → 00:28.315` | `00:26.875–00:28.250` | `L07`: *"Sudah berkarat."* | Land the turn in detail: tight locked insert on the third nail from the left showing the rusted key under the visible bulb edge, holding `0.685 s` in silence after `L07`. |
| **S08** | `00:29.000–00:33.000` (`696–791`, 96 f) | 4.000 s | `back_room` | `close` | `bg`, `set`, `light-spill`, `character`, `prop`, `light-source`, `subtitle` | `idle` | `hangingLamp` | `key_ring` | `00:29.375 → 00:32.495` | `00:29.375–00:32.500` | `L08`: *"Jangan jawab kalau dipanggil pakai barang, bukan nama."* | Close on recognition without a face: Iyan stands motionless holding his unlit torch and key ring in `0.375 s` of silence, `L08` drops Rule 1 flatly, and the frame holds `0.505 s` in stillness. |

---

## 4. Blocking, Lighting & Build Notes for Stage 5

These notes eliminate guesswork during Stage 5a (per-shot stills gate) and Stage 5b (motion build). Do not invent elements outside this spec.

- **Safe zones (placeholder warning):** Keep all light fixtures, key props, and focal silhouettes inside `SAFE` (`top: 220`, `bottom: 420`, `right: 220`, `subtitleTop: 1200`, `subtitleBottom: 1360` in `scaffold/src/theme.ts`). Remember `SAFE` is still a placeholder until measured on `@tqq.mov` (D10).
- **One light source per shot — torch OFF inside `back_room`:**
  - `S01` (`road`): Iyan's torch lens is visible in hand (left-of-center, clearing `SAFE.bottom`), throwing a single feathered amber cone rightward across wet blue-black asphalt (`world.deep`) onto the weathered timber gate (`world.surface`). No moon glow, no streetlamp, no lit porch window.
  - `S02`–`S08` (`back_room`): Once Iyan reaches the back-room threshold, his torch is **switched off** (carried as a monochrome silhouette prop only). The hanging tungsten bulb (`Layers.tsx` fixture style, clearing `SAFE.top` and `SAFE.right`) is the sole light source for every interior shot.
- **Per-shot staging details:**
  - `S02`: Doorframe blocks left-third to center; *yang bawa sapu* places the *sapu lidi* across the open doorway (bristles resting on the floor, handle horizontal across the jamb) and exits off-frame right/left without turning their head; Iyan enters from the far edge watching.
  - `S03`: Tighter medium on the doorway threshold; Iyan reaches down, lifts the *sapu lidi* aside, sets it leaning vertically beside the jamb, and steps inward.
  - `S04`: Matches the proof-still geometry (`Layers.tsx`): dark doorway on the left, damp moss-plaster wall (`world.mid`) behind, timber table and wall shelves on the right holding rows of ordinary kampung objects (mugs, folded cloth, basket, tin, sandal — strictly `world.surface`/`world.deep`, zero accent colour).
  - `S05`: Medium on the timber table under the lamp cone; Iyan's monochrome right hand reaches toward a resting object and stops just above it (do not draw cartoon steam lines — the stillness and `L05` carry the warmth).
  - `S06`: Medium re-framed onto the damp plaster back wall where a horizontal wooden peg/nail rail holds at least four nails left-to-right under the visible hanging bulb. Nails 1 and 2 hold small dark silhouettes or remain clearly legible positions; **nail 3 from the left** holds a distinct key silhouette. Iyan stands foreground-left holding his grandmother's key ring as he turns toward the wall; apply the single motivated layer-stack scale push `1.00 → 1.05` (`transformOrigin` centered on nail 3).
  - `S07`: Tight insert on the wooden rail (`nails 1–3` clearly countable from the left edge of the rail so "paku ketiga dari kiri" reads immediately without text). Keep the lower rim and glowing bulb of `hangingLamp` visible at the top of the frame (`y ≈ 310`, below `SAFE.top`) so D5's visible-source rule holds on the insert. Render rust on the key using silhouette pitting and `world.surface`/`world.deep` tonal contrast against the amber-lit plaster wall — **never** paint the key with `PALETTE.accent` or an unapproved orange/red hex.
  - `S08`: Chest-up close on Iyan, offset left-of-center (`cast.ink` torso, `cast.paper` blank oval head and hands, unlit torch in one hand, key ring clearly silhouetted in the other). Hanging bulb glows behind/right of him inside safe margins; `light-spill` remains strictly behind `character`.
- **Audio bed (D7):** No music for ep01. Continuous low-level kampung night room tone underneath `S01`–`S08` so silent beats (`S03` opening, `S07` tail, `S08` bookends) feel alive rather than digital dead air. Mount each `L01.wav`–`L08.wav` inside its shot's `<Sequence>` at local offset `round((audioIn - shot.in) * 24)` frames.
- **Assets required for buildability check:**
  - **2 sets:** `road`, `back_room`
  - **2 figures:** `Iyan`, `yang bawa sapu`
  - **6 actions (all inside the locked 8-action kit):** `walk`, `set_down`, `lift`, `idle`, `reach`, `turn`
  - **4 foreground/story props:** `torch`, `broom`, `key_ring`, `rusted_key` (plus static `world.*` room clutter on `back_room` table/shelves)

---

## 5. 15-Second Slice Windows (G1) & Stills Gate

Per `WORKFLOW.md`, `projects/ep01/shotlist.json` stays the full episode (`792 frames` / `33.000 s`) and is never overwritten by the 15-second slice. Two exact `360`-frame (`15.000 s`) windows align cleanly on shot cuts:

- **Turn slice (recommended for G1 comprehension test):** `S05–S08` (`00:18.000–00:33.000`, frames `432–791`, `360 frames` exact) — escalation, wall reveal, rusted key insert, and Rule 1 closing.
- **Opening slice (pipeline / Act-1 proof):** `S01–S03` (`00:00.000–00:15.000`, frames `0–359`, `360 frames` exact) — night road arrival, broom warning, and crossing the threshold.

**Stage 5a gate:** Before any motion is rendered, submit one still per shot (`S01`–`S08`, 8 stills total) for Director approval on framing, single visible light source, zero cast hue, PG compliance, and safe-zone clearance.
