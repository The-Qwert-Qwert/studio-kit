#!/usr/bin/env python3
"""Validate script.json against shared/script.schema.json and studio pacing rules.

Standard library only.

    python3 tools/check-script.py projects/_template/script.json
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_SCHEMA = os.path.join(ROOT, "shared", "script.schema.json")
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from schema_check import validate_against_schema


def fail(msg):
    print(f"  FAIL  {msg}")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", help="path to script.json")
    ap.add_argument("--schema", default=DEFAULT_SCHEMA)
    ap.add_argument("--allow-wordcount-drift", action="store_true",
                    help="warn instead of failing when actual word count != episode.wordCount")
    args = ap.parse_args()

    try:
        with open(args.path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return fail(f"no such file: {args.path}")
    except json.JSONDecodeError as e:
        return fail(f"not valid JSON: {e}")

    try:
        with open(args.schema, encoding="utf-8") as f:
            schema = json.load(f)
    except FileNotFoundError:
        return fail(f"missing schema: {args.schema}")

    problems = 0
    schema_errors = validate_against_schema(data, schema)
    for err in schema_errors:
        problems += fail(f"schema: {err}")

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
            msg = f"{epid}: wordCount={declared_words} but actual spoken words={actual_words}"
            if args.allow_wordcount_drift:
                print(f"  WARN  {msg}")
            else:
                problems += fail(msg)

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
                    problems += fail(f"{epid}: duplicate line id across chapter: {lid}")
                seen_ids.add(lid)
            t_in = l.get("in")
            t_dur = l.get("dur")
            if isinstance(t_in, (int, float)) and isinstance(t_dur, (int, float)):
                if prev_id and t_in < prev_end - 0.001:
                    problems += fail(f"{epid}: {lid} starts at {t_in:.3f}s before {prev_id} ends at {prev_end:.3f}s")
                end = t_in + t_dur
                if isinstance(target_sec, (int, float)) and end > target_sec + 0.001:
                    problems += fail(f"{epid}: {lid} ends at {end:.3f}s > targetDurationSec {target_sec}s")
                prev_end = end
                prev_id = lid

    if problems:
        print(f"\n{problems} problem(s). Script does not meet contract.")
        return 1

    total_lines = sum(len(ep.get("lines", [])) for ep in episodes if isinstance(ep, dict))
    print(f"  ok    {len(episodes)} episode(s), {total_lines} line(s), schema + chapter IDs valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
