# tools

Four small scripts that make the house rules executable. Python 3 standard library
only — nothing to install. The TTS one needs an API key in the environment.

| Script | Rule it enforces | Run |
| --- | --- | --- |
| `check-script.py` | `script.json` matches `shared/script.schema.json` before anyone builds on it | `python3 tools/check-script.py` (every `projects/*/script.json`) or `python3 tools/check-script.py projects/ep01/script.json` |
| `tts.py` | one line = one request; existing audio is never re-performed | `GEMINI_API_KEY=... python3 tools/tts.py --script projects/ep01/script.json --out projects/ep01/audio --target-sec 30` |
| `vo-status.py` | a manifest built across several days still describes the whole episode | `python3 tools/vo-status.py --script projects/ep01/script.json --audio projects/ep01/audio` |
| `check-names.py` | a banned name fails the build instead of shipping | `python3 tools/check-names.py` (`--list` to see the list) |

`npm run verify` runs `check-env`, `check-names`, `check-script` and `check-shotlist`
before the typecheck, so a script or a shot list that breaks its own contract fails the
build rather than the render. `projects/_template/` is skipped: its placeholders are
deliberately not valid values.

`check-script.py` is a subset validator, not a JSON Schema implementation. It covers the
keywords the two contract files use and **fails on a keyword it does not know** — a
contract that quietly stops checking is worse than one that fails loudly.

## Setup, once

1. `cp tools/voice.config.template.json tools/voice.config.json`, fill the voice,
   and set `"locked": true` only after the owner has heard a test line. `tts.py`
   refuses to run on an unlocked voice, on purpose.
2. Put the owner's banned names in `tools/blocked-names.txt`, one per line.
3. Keep the API key in the environment or a secret store — never in a committed file.

## Why `tts.py` skips audio that exists

The TTS API is not deterministic: identical text and settings returned 5.13 s and
6.14 s on two calls, with near-zero sample correlation. Two different performances.
So a line is generated once and committed, and only re-performed on purpose
(`--force`) or when its text, voice, style or pitch changed (`--rebuild-stale`).
That is also why VO comes before the shot list: the measured durations are the
timing everyone downstream uses.

`tts.py` writes, per line: the `.wav`, its measured duration, an RMS envelope for
the mouth animation, and a cache key so a config change can't silently re-perform
anything.

## Not included

- No 2D renderer. The build pipeline is a separate scaffold (`package.json`,
  Remotion composition) — the kit deliberately ships rules, not a stack.
- No loudness normalisation check on the final mix, and no music. Music licensing
  stays an open question in `BRIEF.md` until it's licensed.
