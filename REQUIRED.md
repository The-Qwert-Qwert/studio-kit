# Required — what to install, and what not to

Checked against Remotion's current docs on 6 Dec 2026. Run `bash tools/check-env.sh`
to see what a machine already has.

The short answer: **he may need to install nothing at all.** The list depends on how
much of the work he does, not on the project.

## Tier 0 — review notes and creative decisions (no install)

| Needs | Why |
| --- | --- |
| A browser | watch the render, read the brief |
| The AI chat he already uses (ChatGPT / Claude / Gemini, free tier is enough) | optional: run `prompts/scriptwriter.md`, `prompts/director.md`, `prompts/reviewer.md` |
| A text editor, or a Google Doc | edit `BRIEF.md`, write notes |

That is a complete contributor setup for splits **A. Commissioner** and **B. Co-writer**.
Nothing to buy, nothing to configure.

## Tier 1 — exchanging files

| Needs | Why | Skip if |
| --- | --- | --- |
| A git host account (GitHub, GitLab, Gitea — any) | the versioned handover: commits, diffs, "which file is latest" stops being a question | you're happy zipping a folder per stage |

No git client, no command line: every host has upload-and-commit in the browser.

## Tier 2 — building and rendering (whoever runs the build, usually us)

| Needs | Version | Why |
| --- | --- | --- |
| **Node.js** | 20 LTS (16 is Remotion's floor, 20 is the safe one) | runs Remotion, the build, the type checker |
| **npm** | ships with Node | installs the render pipeline |
| **git** | any recent | stages are handed over as commits |
| **Python 3** | 3.10+ | `tts.py`, `vo-status.py`, `check-names.py` (standard library only) |
| **Remotion** | latest 4.x, via `npm` | the renderer. **Do not pre-install Chrome** |
| Disk | ~2–3 GB per project | `node_modules` plus Remotion's downloaded browser |
| RAM | 8 GB comfortable | renders are CPU-bound; a 30 s 1080×1920 cut is minutes, not hours |
| Linux only | glibc 2.35+ | Remotion's stated floor; older distros and Alpine are unsupported |
| macOS only | macOS 15 (Sequoia)+ | Remotion's stated floor |

A GPU is **optional**: software encoding works and produces the same frames. A GPU
only helps if its encoder initialises — see `shared/tech-notes.md` for how to prove
that in 30 frames, and for the failure it produces when the encoder is listed but the
device is not usable.

**ffmpeg** is optional: Remotion renders without it. Install it for audio inspection,
loudness checks and trimming a scratch take.

**Chrome / Chromium** is not a prerequisite. Remotion downloads *Chrome Headless
Shell* into `node_modules` the first time something needs a browser, which is the
first render.

### Prove a machine can build, in five minutes

```bash
cd scaffold
npm install          # ~1 min, 247 packages
npm run typecheck    # 0 errors
npm run still        # out/still.png
npm run render       # out/slice.mp4 — 15 s, 1080x1920, 360 frames, < 1 min on a laptop
```

If those four lines pass, the machine can run the project. Verified here on
6 Dec 2026 (Node 20.20.2, npm 10.8.2, Linux): install 1 min, still ~40 s including
the browser download, full slice render 45 s, output exactly 15.000 s at
1080x1920 / 24 fps (D3). A missing font or a broken `npm` shows up on line 3, not on the
day of a deadline.

## Accounts

| Account | Needed when | Notes |
| --- | --- | --- |
| TTS provider key (e.g. Gemini) | the day VO starts, never before | keep it in the environment, never in the repo; `.gitignore` already blocks `.env` |
| Git host | when you stop zipping | free tier is enough |
| A music library | only after a licence is chosen | still an open question in `BRIEF.md` |

## What is explicitly *not* required

OpenBot · Chrome/Chromium · Adobe Creative Cloud · Figma · Docker · a database ·
a GPU · a paid AI subscription.

## Scripts in `tools/`

- `check-env.sh` — prints installed vs required, exits 1 on a missing requirement.
- `tts.py` — one line = one request, skips audio that exists.
- `vo-status.py` — rebuilds the VO manifest from the wav files present.
- `check-names.py` — fails on a banned name.

All four use only the Python standard library. `tts.py` additionally needs the TTS
API key in the environment; it talks to the provider with `urllib`, so no `curl`
and no `pip install`.
