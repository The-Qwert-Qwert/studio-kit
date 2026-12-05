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
