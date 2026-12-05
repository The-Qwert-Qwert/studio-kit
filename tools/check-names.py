#!/usr/bin/env python3
"""Fail if a blocked name appears in the show.

Owner rule of 2026-12-05: some names are off limits for characters. The list
lives in tools/blocked-names.txt, not in a chat message that dies with the
context window. This checker makes the rule executable.

    python3 tools/check-names.py              # scan the repo
    python3 tools/check-names.py --list       # what is blocked

Exit code 1 on a hit, so it can run before any render or upload.
"""

import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BLOCKLIST = os.path.join(HERE, "blocked-names.txt")
EXTS = {".md", ".json", ".ts", ".tsx", ".py", ".txt"}
SKIP_DIRS = {"node_modules", ".git", "out", "stills", ".remotion", "dist", "build"}
# The checker and its list necessarily contain the names they police.
SKIP_FILES = {"blocked-names.txt", "check-names.py"}


def load_blocked():
    names = []
    with open(BLOCKLIST, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                names.append(line.lower())
    return names


# A line that names the ban in order to document it ("banned name: ...") is not
# a use of the name. Without this the rule file itself fails the check.
DOC_MARKERS = re.compile(r"\b(banned|blocked|forbidden|dilarang|jangan pakai)\b", re.IGNORECASE)


def scan(path, pattern):
    hits = []
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            for n, line in enumerate(f, 1):
                for m in pattern.finditer(line):
                    if DOC_MARKERS.search(line):
                        continue
                    hits.append((path, n, m.group(0), line.strip()[:120]))
    except OSError:
        pass
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    names = load_blocked()
    if args.list or not names:
        print("blocked:", ", ".join(names) if names else "(none)")
        return 0

    pattern = re.compile(r"\b(" + "|".join(re.escape(n) for n in names) + r")\b", re.IGNORECASE)
    hits = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if fn in SKIP_FILES:
                continue
            if os.path.splitext(fn)[1].lower() in EXTS:
                hits.extend(scan(os.path.join(base, fn), pattern))

    if not hits:
        print(f"ok: no blocked name ({', '.join(names)}) in {ROOT}")
        return 0

    print(f"BLOCKED NAME FOUND ({len(hits)}):", file=sys.stderr)
    for path, n, word, line in hits:
        print(f"  {os.path.relpath(path, ROOT)}:{n}: '{word}' -> {line}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
