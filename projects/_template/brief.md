# Episode brief — <slug>

Owner: producer · Locked: no · Date: <YYYY-MM-DD>

| Decision | Value |
| --- | --- |
| Episode / chapter | `ep01` / `ch01` |
| Target runtime | `<n>` s (the shot list must add up to this exactly) |
| Story job | what this episode does for the series in one line |
| Cast on screen | names from `BRIEF.md`, and nobody else |
| Sets | which built sets, by id from `shared/style-guide.md` |
| Lines | how many spoken lines, and who speaks them |
| Accent prop | the one accent, per shot |
| Publish slot | date and time it goes out |

## Constraints

- Anything the scriptwriter must not do (words to avoid, a beat that cannot appear).
- Anything the animator must not build (a set that is not ready, an action that does not exist).

## Done means

- Script written, frozen, validated against `shared/script.schema.json`.
- VO generated once per line, durations measured.
- Shot list signed by the director, passing `tools/check-shotlist.py`.
- Render reviewed with frame-referenced notes, no `must` items open.
