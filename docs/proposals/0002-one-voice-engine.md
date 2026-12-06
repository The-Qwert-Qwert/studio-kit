# 0002 — Choose the one voice: a local TTS engine, or the cloud engine we already target

Status: proposal · Author: producer · Date: 2026-12-06 · Decision it needs: approve, change, or reject
How it lands: a PR whose only job is this file. Merged = approved, and the approval names the
engine.

## What changes

One voice is locked for the whole series, in `tools/voice.config.json` with a lock date (D2).
This proposal settles **which engine** produces it, because two candidates now exist:

- **Local:** Kokoro 82M (Apache 2.0) or Chatterbox (MIT), on the partner's RTX 3060. Cost $0,
  no quota, no rate limit, and the licence is commercial-safe, which matters because the
  account is personal and may carry ads later.
- **Cloud:** the engine `tools/tts.py` already talks to, with the provider key in the
  environment and a measured rate limit (the config template records 3 requests/min,
  21 s minimum interval).

`tools/tts.py` currently speaks only to the cloud provider, so a local engine means a small
adapter — that is the build part of this proposal, and it is why it cannot be done silently.

## Why now

The voice blocks the whole pipeline: nothing is timed until it exists, and the first line of
ep01 is the first artefact anyone measures. The partner's note assumed a local scratch voice
with a cloud voice swapped in later, which D9 refuses — so the choice has to be made once,
now, by ear, and not by whichever script happens to be handy at the moment.

## What it costs

- **Money:** local is $0. Cloud is a quota the project has not budgeted (Q7 is still open), and
  a 9-line episode at 3 requests/min is a few minutes per episode, not a problem.
- **Time:** local costs one adapter in `tools/tts.py` (an animator task, one PR). Cloud costs
  nothing to start but nothing is free after the free tier.
- **Quality:** the real trade. A 2024-era 82M model is fast and consistent; the cloud engine is
  better at Indonesian prosody. One listen to one sentence decides it, and the decision stands
  for the season.
- **Consistency:** both are non-deterministic, which changes nothing: the rule is already that
  a performed line is kept, never re-requested.
- **Reversibility:** changing engine after the first measured line re-times every shot list.
  That is D2's whole point. Reversible before the first line, expensive after it.

## What it touches

`tools/voice.config.json` (`engine`, `endpoint`, `voice`, `locked`, `locked_on`), and
`tools/tts.py` if local wins. If cloud wins, nothing changes except the filled config.

## What it does not do

It does not choose the narrator's gender or the performance style, which are part of the same
one-line listen. It does not license music (Q6, still none for ep01). It does not touch timing.

## How we would know it worked

`tools/tts.py --line <one sentence>` produces a `.wav`, `tools/vo-status.py` measures it, and
the duration lands inside the D4 band for the episode. If the same line, generated twice,
comes back with different durations, that is expected — the file is kept, not regenerated.

## If it is rejected

Lock the cloud engine in the same config file and record the quota as a line in
`REQUIREMENTS.md`, with a number in Q7. The pipeline is otherwise identical.
