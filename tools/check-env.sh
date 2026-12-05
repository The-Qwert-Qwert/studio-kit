#!/usr/bin/env bash
# What is installed, against what this project needs. Nothing is installed here.
#   bash tools/check-env.sh
# Exit 1 when something REQUIRED is missing.

set -u
ok=0; missing=0
note() { printf '  %-28s %s\n' "$1" "$2"; }
have() { command -v "$1" >/dev/null 2>&1; }

echo "REQUIRED to build renders"
if have node; then
  v=$(node -v | sed 's/^v//'); major=${v%%.*}
  if [ "$major" -ge 20 ]; then note "node" "v$v  ok"; ok=$((ok+1))
  elif [ "$major" -ge 16 ]; then note "node" "v$v  works, 20 LTS recommended"; ok=$((ok+1))
  else note "node" "v$v  TOO OLD (need 16+, 20 LTS)"; missing=$((missing+1)); fi
else note "node" "MISSING — install Node 20 LTS"; missing=$((missing+1)); fi

if have npm; then note "npm" "$(npm -v)  ok"; ok=$((ok+1))
else note "npm" "MISSING — comes with Node"; missing=$((missing+1)); fi

if have git; then note "git" "$(git --version | awk '{print $3}')  ok"; ok=$((ok+1))
else note "git" "MISSING — version control is how stages are handed over"; missing=$((missing+1)); fi

echo
echo "REQUIRED for the tools/ scripts"
if have python3; then note "python3" "$(python3 -V 2>&1 | awk '{print $2}')  ok"; ok=$((ok+1))
else note "python3" "MISSING — tts.py, vo-status.py, check-names.py"; missing=$((missing+1)); fi

echo
echo "OPTIONAL (nice to have)"
if have ffmpeg; then note "ffmpeg" "$(ffmpeg -version 2>/dev/null | head -1 | awk '{print $3}')  ok"
else note "ffmpeg" "not installed — Remotion renders without it; useful for audio checks"; fi
if have jq; then note "jq" "$(jq --version)  ok"; else note "jq" "not installed — handy for reading script.json"; fi

echo
echo "NOT NEEDED (say so before anyone installs them)"
note "OpenBot" "no — the interface is files"
note "Chrome / Chromium" "no — Remotion downloads Chrome Headless Shell on first render"
note "Adobe / Figma" "no — 2D is built in code"
note "Docker" "no — not part of this workflow"

echo
if [ "$missing" -gt 0 ]; then
  echo "$missing required item(s) missing. See REQUIRED.md."
  exit 1
fi
echo "All required items present ($ok checked). ready to build."
