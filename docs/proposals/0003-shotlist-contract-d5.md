# 0003 — Bring the shot list contract up to D5 before stage 4 opens

Status: proposal · Author: producer (from the director's review) · Date: 2026-12-06
Decision it needs: approve, change, or reject
How it lands: a PR whose only job is this file, then one PR against
`shared/shotlist.schema.json` and `tools/check-shotlist.py`.

## What changes

`shared/shotlist.schema.json` is written for a cast with faces and a decorative accent prop.
It no longer matches what D5 asks a shot to declare. Four fields:

1. **`set`** — add the enum of the five locked sets (`gang`, `warung`, `front_room`,
   `back_room`, `road`), required. The script contract already carries this; a shot list that
   names a set the builder does not have is the same bug one stage later.
2. **`lightSource`** — a required sibling to `accentProp`: *where the one visible light comes
   from in this shot* (`hangingLamp`, `keroseneLamp`, `torch`, `streetlamp`, `window`, `none`).
   D5 says one visible source per frame; the schema currently has nowhere to say which, so the
   rule cannot be checked.
3. **`expression`** — remove it, or mark it deprecated. The cast has no facial features (D5);
   a field that cannot be filled invites a shot that pretends otherwise.
4. **`audioIn`** — an optional per-shot anchor to the `.wav` start, separate from
   `subtitle.in`. A subtitle may sit a beat after the line starts; today the schema forces one
   number to do two jobs.

`tools/check-shotlist.py` must then fail a shot that omits `set` or `lightSource`, and check
that every `audioIn` falls inside a committed line's measured span.

## Why now

Stage 4 has not opened yet, and the script contract already cost one rejected PR because it
described a different project. Fixing the shot list after a director has written one against
the old schema costs a rewrite of the timing; fixing it now costs one file.

## What it costs

- **Money:** none.
- **Time:** one small PR, before stage 4. Half a day, not a week.
- **Maintenance:** every future shot list carries two more required fields — which is the
  point.
- **Reversibility:** a schema edit; bump `schemaVersion` and both files change together.

## What it touches

`shared/shotlist.schema.json`, `tools/check-shotlist.py`, `projects/_template/shotlist.json`,
and the shot-list section of `DIVISION.md`. No decision changes: this executes D5, it does not
amend it.

## What it does not do

It does not add camera moves, layer counts, or a `shotlist.md` contract — the treatment stays
prose, as `prompts/director.md` describes it. It does not touch `script.schema.json`.

## How we would know it worked

The ep01 shot list passes `check-shotlist.py` on the first attempt, with `set` and
`lightSource` on every shot, and no reviewer remark of the form "which light is this?".

## If it is rejected

Keep the current schema and carry `set` and the light source in `intent` as prose, which is
what the director will do anyway — and accept that the D5 one-light rule stays unenforced
until the stills gate catches it by eye, one shot at a time.
