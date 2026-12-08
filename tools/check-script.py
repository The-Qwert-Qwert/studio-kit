#!/usr/bin/env python3
"""Validate script.json against shared/script.schema.json and studio pacing rules.

Usage:
    python3 tools/check-script.py
    python3 tools/check-script.py projects/ep01/script.json
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DEFAULT_SCHEMA = ROOT / "shared" / "script.schema.json"
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from schema_check import validate_against_schema


def check_file(path: Path, schema: dict, allow_wordcount_drift: bool = False) -> list[str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"{path}: no such file"]
    except json.JSONDecodeError as exc:
        return [f"{path}: not valid JSON - {exc}"]

    errors = [f"{path}: schema: {e}" for e in validate_against_schema(data, schema)]

    seen_ids = set()
    episodes = data.get("episodes") if isinstance(data.get("episodes"), list) else []
    for ep in episodes:
        if not isinstance(ep, dict):
            continue
        epid = ep.get("episode", "?")
        lines = ep.get("lines") if isinstance(ep.get("lines"), list) else []

        actual_words = sum(len(str(l.get("text", "")).split()) for l in lines if isinstance(l, dict))
        declared_words = ep.get("wordCount")
        if isinstance(declared_words, int) and actual_words != declared_words:
            msg = f"{path}: {epid}: wordCount={declared_words} but actual spoken words={actual_words}"
            if allow_wordcount_drift:
                print(f"  WARN  {msg}")
            else:
                errors.append(msg)

        target_sec = ep.get("targetDurationSec")
        ordered = sorted(
            [l for l in lines if isinstance(l, dict)],
            key=lambda l: l.get("in", 0) if isinstance(l.get("in"), (int, float)) else 0,
        )
        prev_end = 0.0
        prev_id = None
        for l in ordered:
            lid = l.get("id")
            if isinstance(lid, str):
                if lid in seen_ids:
                    errors.append(f"{path}: {epid}: duplicate line id across chapter: {lid}")
                seen_ids.add(lid)
            t_in = l.get("in")
            t_dur = l.get("dur")
            if isinstance(t_in, (int, float)) and isinstance(t_dur, (int, float)):
                if prev_id and t_in < prev_end - 0.001:
                    errors.append(
                        f"{path}: {epid}: {lid} starts at {t_in:.3f}s before {prev_id} ends at {prev_end:.3f}s"
                    )
                end = t_in + t_dur
                if isinstance(target_sec, (int, float)) and end > target_sec + 0.001:
                    errors.append(
                        f"{path}: {epid}: {lid} ends at {end:.3f}s > targetDurationSec {target_sec}s"
                    )
                prev_end = end
                prev_id = lid

    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*", help="script.json path(s); defaults to projects/*/script.json")
    ap.add_argument("--schema", default=str(DEFAULT_SCHEMA))
    ap.add_argument("--allow-wordcount-drift", action="store_true")
    args = ap.parse_args()

    try:
        schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"  FAIL  missing schema: {args.schema}")
        return 1

    if args.paths:
        files = [Path(p) for p in args.paths]
    else:
        files = sorted(
            p for p in (ROOT / "projects").glob("*/script.json")
            if "_template" not in p.parts
        )

    if not files:
        print("  ok    no script.json to check yet")
        return 0

    problems: list[str] = []
    for path in files:
        errs = check_file(path, schema, args.allow_wordcount_drift)
        if errs:
            problems.extend(errs)
            print(f"  FAIL  {path}")
        else:
            print(f"  ok    {path}")

    if problems:
        print()
        for err in problems:
            print(f"  {err}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())