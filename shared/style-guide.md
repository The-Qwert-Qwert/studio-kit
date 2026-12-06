# Style Guide — KAMPUNG KOSONG

Owner: director (**Kade**) · Stage: **2 (palette locked)** · Last updated: 2026-12-06
Enforces `DECISIONS.md` **D1** (2D layer stack), **D3** (24 fps), **D4** (30 s target), **D5** (monochrome cast in a coloured world), **D6** (PG), and **D7** (Bahasa Indonesia only, personal account). Source of truth for all colour values is `scaffold/src/theme.ts` (`PALETTE`). This document accumulates from stage 2 forward; nothing in a composition may contradict it without a new line in `DECISIONS.md`.

---

## 1. Palette (D5)

**Director's cast decision (closing D5's open note):** the cast drops the scaffold's old warm cream (`#e8dfd2`) and locks to a **cold, strictly achromatic two-tone** (`R = G = B`, 0% saturation). Warm paper carries hue and bleeds into tungsten/kerosene light; neutral paper holds crisp separation against a coloured nocturnal world so any future violation of the no-hue rule is immediately visible.

| Token | Hex | Role | May be used for | May NOT be used for |
| --- | --- | --- | --- | --- |
| `PALETTE.cast.ink` *(alias `PALETTE.ink`)* | `#0d0d0d` | Cast ink line and silhouette mass (`R=G=B`, 0% sat) | Figure torso, limbs, neck, head/hand outlines, burned-in subtitle drop shadow | Background fills, light cones, or any tinted shadow on a set |
| `PALETTE.cast.paper` | `#dedede` | Cast neutral paper fill (`R=G=B`, 0% sat) | Blank faceless head, monochrome hands, incandescent filament core inside a visible lamp bulb, burned-in Bahasa subtitle text | Set walls, sky, furniture, or decorative props; never warmed or tinted on a figure |
| `PALETTE.world.deep` *(alias `PALETTE.tone1`)* | `#121b22` | Wet asphalt blue-black (low-sat nocturnal shadow) | Night sky, exterior asphalt, dark ceilings, unlit doorway voids, deep floor shadows, cast shadows projected onto walls/floors, unlit metal lamp shades | Any pixel on a person; flat lifeless grey substitutes |
| `PALETTE.world.mid` *(alias `PALETTE.tone2`)* | `#293733` | Damp moss-plaster (low-sat architectural midtone) | Interior plaster walls, kampung concrete, night foliage, distant surfaces that separate an ink silhouette from the dark | Any pixel on a person; bright daytime fills |
| `PALETTE.world.surface` *(alias `PALETTE.tone3`)* | `#43382e` | Weathered kampung timber (low-sat warm wood/earth) | Wooden tables, benches, doorframes, ceiling beams, floorboards, shelves, wall wainscoting | Any pixel on a person; acting as a rival warm accent colour |
| `PALETTE.accent` | `#e0a143` | The visible light source (warm tungsten / kerosene / sodium amber) | The single practical light source in frame (bulb, lamp flame, sodium streetlamp, torch lens) and its motivated spill/cone on world surfaces | Decorative props (mugs, clothes, signs), a second competing light in the same frame, or any fill/tint composited on top of a person |

### Hard colour rules

1. **Zero hue on cast.** Every pixel belonging to a person must come exclusively from `PALETTE.cast.ink` (`#0d0d0d`) and `PALETTE.cast.paper` (`#dedede`). No facial features (no eyes, no mouth, no nose); identity is carried by the object in hand (`SERIES.md`).
2. **One exception in the entire season.** Colour touches a person **once**: the season's last shot (`DECISIONS.md` D5). That shot requires an explicit signed note in its shot list; no earlier episode may spend it.
3. **No second light temperature in the same frame.** `PALETTE.accent` (`#e0a143`) is the default practical light across the house and road sets (kerosene lamp, hanging bulb, sodium streetlamp, tungsten torch). If a later set (e.g., *warung* fluorescent tube or phone screen) requires a cooler light source, it must be added as an explicit set-level token in `scaffold/src/theme.ts` and used **alone** in shots on that set — never mixed with `#e0a143` in the same frame.
4. **No magic hex strings in components.** Every fill, stroke, gradient stop, and shadow in `scaffold/src/compositions/` reads from `PALETTE`.

---

## 2. The One-Light-Source Rule

Every frame has **exactly one visible light source inside the frame** — a hanging bulb, kerosene lamp, streetlamp, torch head/beam, doorway window, or phone screen.

- **Visible means in shot.** No off-camera softbox, no unmotivated rim light, no ambient fill brightening both sides of a room. If a surface catches light, a stranger must be able to point to the source inside the 1080×1920 frame.
- **Motivated falloff.** Areas away from the source drop into `PALETTE.world.deep` (`#121b22`). Cast shadows fall away from the source onto world surfaces, never randomly.
- **No colour bleed onto the cast.** The light cone and surface bounce render on the `light-spill` layer (`z 1`) **strictly behind** the `character` layer (`z 2`). The figure reads as watched from the dark because the illuminated wall behind them creates silhouette separation — never because amber light tints the figure's body or head.

### Worked example — Proof Still (`scaffold/out/still.png`, `Slice` frame 45)

- **Set:** Night kampung interior — damp moss-plaster wall (`world.mid` `#293733`), timber beam and doorway frame on the left dropping into night void (`world.deep` `#121b22`), weathered wooden table on the right (`world.surface` `#43382e`).
- **Visible light source:** One hanging bare tungsten bulb under a dark conical enamel shade (`x: 700, y: 504`, well inside the safe zone). Its cord drops straight from the ceiling rafter, locking the fixture to the architecture.
- **Light behaviour:** The shade shapes a downward amber cone (`PALETTE.accent` `#e0a143` fading from 56% to 0% opacity) plus a soft wall wash and a tight tabletop pool directly underneath (`z 1`). The figure's shadow falls down-left onto the wall in `world.deep`, opposite the bulb.
- **Figure separation:** The monochrome figure stands at `x: 380, y: 940` (`z 2`). Their `#0d0d0d` ink torso silhouettes cleanly against the warmed moss-plaster wall, their blank `#dedede` paper head and hands hold crisp neutral contrast, and zero amber alpha touches a single pixel of the figure.
- **Applying the same rule to ep01's exterior set (*road in front of the house*):** Iyan's torch (*senter*) is the single visible source — lens visible in hand, amber beam sweeping the wet blue-black asphalt (`world.deep`) and wooden gate (`world.surface`). Do not add a lit porch bulb or bright moon competing with the torch in the same shot.

---

## 3. The Accent Rule

- **Maximum one accent per frame, and the accent is the light.** Never spend `PALETTE.accent` on a mug, shirt, door sign, title card ornament, or carried prop.
- **Props read by silhouette and light placement, not decorative colour.** Key rings, brooms, jerrycans, sickles, marbles, and baskets stay legible at 2 cm phone-feed width by clean shape contrast and by entering the lit wall/table zone — not by painting them red or yellow.
- **UI clearance.** The visible light fixture (and any story prop it illuminates) must sit clear of the platform UI overlay margins defined in `SAFE`.

---

## 4. Layer Stack & Layer IDs (2D Contract)

Ordered strictly **back to front**. Shot lists (`shared/shotlist.schema.json`) reference these layer IDs. Motion ("camera moves") is a transform on the stack, never a 3D camera rig (D1).

| z | Layer ID | Owns | Colour tokens allowed |
| --- | --- | --- | --- |
| 0 | `bg` | Night sky, exterior void, ceiling/floor darkness | `PALETTE.world.deep` |
| 0 | `set` | Static architecture and furniture (walls, doorway, road, well, table, shelves) | `PALETTE.world.*` only |
| 1 | `light-spill` | Directional beam, wall wash, surface pool, cast shadows away from light | `PALETTE.accent` (alpha), `PALETTE.world.deep` (alpha) |
| 2 | `character` | Monochrome vector figures (no facial features; `mouthOpen` unused) | `PALETTE.cast.ink`, `PALETTE.cast.paper` only |
| 2 | `prop` | Story objects carried by cast or resting in set (key ring, broom, torch, etc.) | Monochrome (`cast.*`) when held; `world.*` when part of set |
| 3 | `light-source` | Physical visible fixture (`AccentProp` / `LightSource` in scaffold) | `PALETTE.accent`, `PALETTE.world.deep`, `PALETTE.world.surface`, `PALETTE.cast.paper` (filament core only) |
| 4 | `subtitle` | Burned-in Bahasa narration inside `<Sequence>` | `PALETTE.cast.paper` text, `PALETTE.cast.ink` shadow |
| 5 | `guides` | `SafeGuides` (`SHOW_GUIDES = true` while blocking, `false` for all renders) | `PALETTE.accent` (guides only, never in exported video) |

---

## 5. Subtitle Styling (Bahasa Only — D7)

Per **D7**, burned-in subtitles are **Bahasa Indonesia only** — no English burn-in, no dual-language stack. Most of the vertical feed starts muted, so subtitles carry the narrator's words cleanly without pulling focus from the frame.

- **Font:** `Inter, 'DejaVu Sans', system-ui, sans-serif` (already used in `Layers.tsx`, no extra font dependency).
- **Size & weight:** `58px`, weight `600`, line-height `1.25`. Short narrator clauses only — keep each cue to one or two lines max.
- **Colour:** `PALETTE.cast.paper` (`#dedede`) text with `textShadow: 0 4px 18px #0d0d0d` (`PALETTE.cast.ink`). Strictly monochrome — never tinted with `PALETTE.accent`, never boxed in a bright pill.
- **Placement:** Left-aligned at `left: 90`, `right: SAFE.right`, vertically centered inside `SAFE.subtitleTop`–`SAFE.subtitleBottom`.
- **Cut discipline:** Every `<Subtitle>` mounts inside its shot's `<Sequence>` so a subtitle can never cross a cut. In/out timings come strictly from measured voice-over durations (D2), never word-count guesses.

---

## 6. Safe Zones — Placeholder Notice

> **WARNING: `SAFE` in `scaffold/src/theme.ts` is a placeholder, not a measurement.**

Current placeholder values in `scaffold/src/theme.ts`:

- `SAFE.top = 220` (platform header / account chrome)
- `SAFE.bottom = 420` (caption, sound ticker, bottom bar)
- `SAFE.right = 220` (like / comment / share action rail)
- `SAFE.subtitleTop = 1200`, `SAFE.subtitleBottom = 1360`

These numbers **cannot** be treated as verified clearances. Real safe zones wait on the personal TikTok account handle (`BRIEF.md` Q4 / D7). Before the first publish (stage 8):

1. Render a 1080×1920 test frame with `SHOW_GUIDES = true`.
2. Upload it privately to the real personal TikTok account and inspect the live overlay on device.
3. Record the measured pixel clearances back into `SAFE` in `scaffold/src/theme.ts` and replace this notice with the measurement date and device. Never re-guess safe margins inside individual components.

---

## 7. Camera, Pacing & PG Guardrail

- **Locked frame first.** Nothing moves because it can. Any simulated push or pan on the layer stack must name the story beat it serves in `shotlist.json` (`intent`); if it cannot be named, cut the move.
- **Format:** `1080×1920`, `24 fps` everywhere (D3), `30 s` target / `25–40 s` band / `45 s` hard cap (D4). Minimum shot length `1.5 s` (`36` frames) so no cut reads as a flash.
- **PG (D6) & cultural guardrail:** Dread and recognition only. No blood, no wound, no visible death, no lingering on a body. No azan, Quran recitation, prayer imagery, or house of worship as a scare device.
