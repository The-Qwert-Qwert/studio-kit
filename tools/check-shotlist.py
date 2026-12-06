#!/usr/bin/env python3
"""Accept or reject a shot list before anyone builds from it.

Checks the things a schema cannot: that the shot durations add up to the runtime,
that no subtitle crosses a cut, that shots are long enough to read, that fps
matches D3 (24 fps), and that the director actually signed. Standard library only.

    python3 tools/check-shotlist.py projects/_template/shotlist.json
    python3 tools/check-shotlist.py shotlist.json --runtime 30 --allow-unsigned

Exit code 1 on a failure, so it can gate a render.
"""

import argparse
import json
import re
import sys

MIN_SHOT = 1.5
D3_FPS = 24
D4_HARD_CAP = 45.0
SHOT_ID_RE = re.compile(r"^S[0-9]{2}$")


def fail(msg):
    print(f"  FAIL  {msg}")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--runtime", type=float, default=None,
                    help="expected total runtime; defaults to the file's runtimeSec")
    ap.add_argument("--fps", type=int, default=D3_FPS,
                    help=f"required frame rate (default {D3_FPS} per D3)")
    ap.add_argument("--allow-unsigned", action="store_true",
                    help="permit signedBy to be null (blocking only, never a render)")
    args = ap.parse_args()

    try:
        with open(args.path, encoding="utf-8") as f:
            d = json.load(f)
    except FileNotFoundError:
        print(f"  FAIL  no such file: {args.path}")
        return 1
    except json.JSONDecodeError as e:
        print(f"  FAIL  not valid JSON: {e}")
        return 1

    problems = 0
    fps = d.get("fps")
    if fps != args.fps:
        problems += fail(f"fps is {fps}, expected {args.fps} (D3)")

    shots = d.get("shots") or []
    if not shots:
        return fail("no shots")

    ids = [s.get("id") for s in shots]
    if len(set(ids)) != len(ids):
        problems += fail(f"duplicate shot ids: {ids}")
    bad_ids = [i for i in ids if not (isinstance(i, str) and SHOT_ID_RE.match(i))]
    if bad_ids:
        problems += fail(f"shot ids must match S01..S99: {bad_ids}")

    for s in shots:
        sid = s.get("id", "?")
        dur = s.get("dur")
        if not isinstance(dur, (int, float)):
            problems += fail(f"{sid}: dur missing")
            continue
        if dur < MIN_SHOT:
            problems += fail(f"{sid}: {dur}s is shorter than {MIN_SHOT}s — it reads as a flash")
        if not s.get("intent"):
            problems += fail(f"{sid}: no intent — a shot without a story job is decoration")
        if not s.get("layers"):
            problems += fail(f"{sid}: no layers")
        sub = s.get("subtitle")
        if sub is not None:
            if not isinstance(sub, dict) or not isinstance(sub.get("in"), (int, float)) or not isinstance(sub.get("out"), (int, float)):
                problems += fail(f"{sid}: subtitle must have numeric 'in' and 'out'")
            else:
                start = s.get("in", 0)
                end = start + dur
                if not (start <= sub["in"] < sub["out"] <= end):
                    problems += fail(f"{sid}: subtitle {sub['in']}-{sub['out']}s does not sit inside the shot {start:.3f}-{end:.3f}s")

    total = round(sum(s.get("dur") or 0 for s in shots), 3)
    runtime = args.runtime if args.runtime is not None else d.get("runtimeSec")
    if runtime is None:
        problems += fail("no runtimeSec in the file and none passed with --runtime")
    else:
        if abs(total - runtime) > 0.001:
            problems += fail(f"shots add up to {total}s but the runtime is {runtime}s")
        if d.get("episode") != "slice" and runtime > D4_HARD_CAP:
            problems += fail(f"runtimeSec {runtime}s exceeds D4 hard cap ({D4_HARD_CAP}s)")

    # Gaps or overlaps between consecutive shots break the frame arithmetic.
    ordered = sorted(shots, key=lambda s: s.get("in", 0))
    for prev, cur in zip(ordered, ordered[1:]):
        expected = round(prev.get("in", 0) + (prev.get("dur") or 0), 3)
        if abs(expected - cur.get("in", 0)) > 0.001:
            problems += fail(f"{prev.get('id')} ends at {expected}s but {cur.get('id')} starts at {cur.get('in')}s")

    if not args.allow_unsigned and not d.get("signedBy"):
        problems += fail("signedBy is null — the director has not signed this list")

    if problems:
        print(f"\n{problems} problem(s). This list is not buildable.")
        return 1
    print(f"  ok    {len(shots)} shots, {total}s @ {fps}fps, signed by {d.get('signedBy')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())