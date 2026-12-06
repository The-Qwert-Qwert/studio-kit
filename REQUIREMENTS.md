# REQUIREMENTS — platform, format and money constraints

Owner: producer · Written: 2026-12-06. Only constraints that change a decision. A number
that is not verified here is marked open, not estimated.

## Platform

| Item | Value | Source |
| --- | --- | --- |
| Primary surface | TikTok (Indonesia) | `PITCH.md` |
| Secondary surface | Reels and Shorts, same master, only after G4 | `PITCH.md` |
| Account | **personal account we own and manage** (D7), handle **`@tqq.mov`**, display name TQQ (D10) | `BRIEF.md` |
| Sound library | **not available**: commercial-use tracks need a business account. Music is a bought licence or absent | D7 |
| Upload constraints | one master per post; no re-cut for a second surface before G4 | `PITCH.md` |

## Format

| Item | Value |
| --- | --- |
| Frame | 1080×1920, 24 fps (D3) |
| Runtime | 30 s target, band 25–40 s, cap 45 s (D4); per-episode value from the episode brief |
| Frames | 720 for 30 s, 600 for 25 s, 960 for 40 s — `seconds × 24`, never rounded |
| Safe zones | placeholders in `scaffold/src/theme.ts` (`SAFE`) until measured on the real account |
| Subtitles | Bahasa Indonesia only, burned in (D7) |
| Rating | PG (D6): no blood, no visible death, no body lingered on |
| Slot | Selasa and Jumat, 19.30 WIB (D7) |
| Words | zero dialogue; 6–10 narrator lines + one closing line |
| Codec | whatever the scaffold's render command produces; verified output so far: 15.000 s, 1080×1920, 24/1 fps, 360 frames |

## The generation machine (D8)

The partner generates the voice-over and the build on his own machine. `REQUIRED.md` Tier 2 is
the checklist it has to meet: Node 20 LTS, npm, git, Python 3.10+, ~2–3 GB per project,
8 GB RAM comfortable, Linux glibc 2.35+ or macOS 15+. A GPU is optional — software encoding
produces the same frames.

**OS: Windows 11 (D12).** That is outside Remotion's supported floor, so the build runs under
**WSL2 (Ubuntu 22.04+, glibc 2.35+)** and the repo is used from inside WSL. Specs are recorded
in `shared/generation-machine.md`; the four commands from `REQUIRED.md` still have to be run
inside WSL with their output pasted into the first build PR before "it can build it" is a fact.

## Money

| Item | Value |
| --- | --- |
| Engine | **local TTS only** — Kokoro 82M (Apache 2.0) or Chatterbox (MIT) on the generation machine; no cloud engine, no per-line cost (D11) |
| Recurring cost | one narrator read per episode — the only performance cost in the format |
| TTS quota | **none** — the voice is a local engine (D11). What replaces the quota is one listening test per candidate model, not money |
| Music | none for ep01 — room tone only (D7 removes the commercial-library route) |
| Paid assets | none planned; five sets, six figures and one light source per frame are built once |
| Monetisation | not planned and not estimated. No CPM/RPM claim is made anywhere in this repo, because none is verified |

## What is deliberately not required

A GPU, a browser beyond the one Remotion downloads, ffmpeg, Adobe or Figma, Docker, a
database, a paid AI subscription. See `REQUIRED.md`, which records what a collaborator
actually needs (often nothing) and why.

## Obligations that are not technical

- Cultural guardrail in `BRIEF.md`: no azan, no recitation, no prayer imagery, no house of
  worship as a scare device.
- Rights: the repo is public and the project is private-by-default in copyright terms.
  Agree in writing who owns the output before the first publish — that line belongs here
  once the owner answers.
