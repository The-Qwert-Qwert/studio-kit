#!/usr/bin/env python3
"""Cross-platform environment check (Windows, macOS, Linux).

Mirrors tools/check-env.sh so `npm run verify` works in PowerShell/CMD as well
as Bash. Standard library only.
"""

import os
import re
import shutil
import subprocess
import sys


def note(label, msg):
    print(f"  {label:<28} {msg}")


def run_ver(cmd):
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        return (res.stdout or res.stderr or "").strip()
    except OSError:
        return None


def main():
    ok = 0
    missing = 0

    print("REQUIRED to build renders")
    node_v = run_ver(["node", "-v"])
    if node_v:
        m = re.match(r"v?(\d+)", node_v)
        major = int(m.group(1)) if m else 0
        if major >= 20:
            note("node", f"{node_v}  ok")
            ok += 1
        elif major >= 16:
            note("node", f"{node_v}  works, 20 LTS recommended")
            ok += 1
        else:
            note("node", f"{node_v}  TOO OLD (need 16+, 20 LTS)")
            missing += 1
    else:
        note("node", "MISSING - install Node 20 LTS")
        missing += 1

    npm_bin = shutil.which("npm")
    npm_v = run_ver([npm_bin, "-v"]) if npm_bin else None
    if npm_v:
        note("npm", f"{npm_v}  ok")
        ok += 1
    else:
        note("npm", "MISSING - comes with Node")
        missing += 1

    git_v = run_ver(["git", "--version"])
    if git_v:
        note("git", f"{git_v.replace('git version ', '')}  ok")
        ok += 1
    else:
        note("git", "MISSING - version control is how stages are handed over")
        missing += 1

    print("\nREQUIRED for the tools/ scripts")
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    if sys.version_info >= (3, 10):
        note("python3", f"{py_ver}  ok")
        ok += 1
    else:
        note("python3", f"{py_ver}  TOO OLD (need 3.10+)")
        missing += 1

    print("\nOPTIONAL (nice to have)")
    ff_v = run_ver(["ffmpeg", "-version"])
    if ff_v:
        first = ff_v.splitlines()[0]
        note("ffmpeg", f"{first[:48]}  ok")
    else:
        note("ffmpeg", "not installed - required only when running tts.py / tts-bench.py")

    scaffold_nm = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scaffold", "node_modules")
    if os.path.isdir(scaffold_nm):
        note("scaffold/node_modules", "installed  ok")
    else:
        note("scaffold/node_modules", "not installed yet - run `npm run setup` before `typecheck`")

    print()
    if missing:
        print(f"{missing} required item(s) missing. See REQUIRED.md.")
        return 1
    print(f"All required items present ({ok} checked). ready to build.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
