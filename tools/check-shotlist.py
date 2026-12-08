#!/usr/bin/env python3
"""Accept or reject a shot list before anyone builds from it.

Checks schema compliance against shared/shotlist.schema.json plus timing rules
that a schema cannot: shot durations sum to runtimeSec, no gaps/overlaps,
no subtitle crosses a cut, shots >= 1.5s, optional cross-check against
script.json / audio manifest.json, and director signature.

Usage:
    python3 tools/check-shotlist.py
    python3 tools/check-shotlist.py projects/_template/shotlist.json --allow-unsigned
    python3 tools/check-shotlist.py projects/ep01/shotlist.json --script projects/ep01/script.json --manifest projects/ep01/audio/manifest.json
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DEFAULT_SCHEMA = ROOT / "shared" / "shotlist.schema.json"
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from schema_check import validate_against_schema

MIN_SHOT = 1.5


def index_script_lines(script_path: Path):
    s = json.loads(script_path.read_text(encoding="utf-8"))
    lines = {}
    if isinstance(s, dict) and isinstance(s.get("episodes"), list):
        for ep in s["episodes"]:
            for l in ep.get("lines", []):
                if "id" in l:
                    lines[l["id"]] = l
    elif isinstance(s, dict) and isinstance(s.get("lines"), list):
        for l in s["lines"]:
            if "id" in l:
                lines[l["id"]] = l
    return lines


def index_manifest_lines(manifest_path: Path):
    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    return {l["id"]: l for l in m.get("lines", []) if "id" in l}


def check_file(path: Path, schema: dict, script_lines, manifest_lines, runtime_override, allow_unsigned: bool):
    problems = []
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"{path}: no such file"]
    except json.JSONDecodeError as e:
        return [f"{path}: not valid JSON: {e}"]

    for err in validate_against_schema(d, schema):
        problems.append(f"{path}: schema: {err}")

    shots = d.get("shots") or []
    if not shots:
        problems.append(f"{path}: no shots")
        return problems

    ids = [s.get("id") for s in shots]
    if len(set(ids)) != len(ids):
        problems.append(f"{path}: duplicate shot ids: {ids}")

    for s in shots:
        sid = s.get("id", "?")
        dur = s.get("dur")
        if not isinstance(dur, (int, float)):
            problems.append(f"{path}: {sid}: dur missing")
            continue
        if dur < MIN_SHOT:
            problems.append(f"{path}: {sid}: {dur}s is shorter than {MIN_SHOT}s")
        start = s.get("in", 0)
        end = start + dur
        sub = s.get("subtitle")
        if sub:
            if not (start - 0.001 <= sub["in"] < sub["out"] <= end + 0.001):
                problems.append(
                    f"{path}: {sid}: subtitle {sub['in']}-{sub['out']}s sits outside shot {start:.3f}-{end:.3f}s"
                )
        audio_in = s.get("audioIn")
        if isinstance(audio_in, (int, float)):
            if not (start - 0.001 <= audio_in <= end + 0.001):
                problems.append(f"{path}: {sid}: audioIn {audio_in}s sits outside shot {start:.3f}-{end:.3f}s")

        lid = s.get("lineId")
        if lid and script_lines is not None:
            if lid not in script_lines:
                problems.append(f"{path}: {sid}: lineId '{lid}' not found in script.json")
            else:
                ldur = script_lines[lid].get("dur")
                if isinstance(ldur, (int, float)) and ldur > dur + 0.001:
                    problems.append(f"{path}: {sid}: shot dur {dur}s < script line {lid} dur {ldur}s")
        if lid and manifest_lines is not None:
            if lid not in manifest_lines:
                problems.append(f"{path}: {sid}: lineId '{lid}' missing from audio manifest")
            else:
                mdur = manifest_lines[lid].get("duration_sec")
                if isinstance(mdur, (int, float)) and mdur > dur + 0.001:
                    problems.append(f"{path}: {sid}: shot dur {dur}s < measured audio {lid} dur {mdur}s")

    total = round(sum(s.get("dur") or 0 for s in shots), 3)
    runtime = runtime_override if runtime_override is not None else d.get("runtimeSec")
    if runtime is None:
        problems.append(f"{path}: no runtimeSec in file and none passed with --runtime")
    elif abs(total - runtime) > 0.001:
        problems.append(f"{path}: shots add up to {total}s but runtimeSec is {runtime}s")

    ordered = sorted(shots, key=lambda s: s.get("in", 0))
    for prev, cur in zip(ordered, ordered[1:]):
        expected = round(prev.get("in", 0) + (prev.get("dur") or 0), 3)
        if abs(expected - cur.get("in", 0)) > 0.001:
            problems.append(
                f"{path}: {prev.get('id')} ends at {expected}s but {cur.get('id')} starts at {cur.get('in')}s"
            )

    if not allow_unsigned and not d.get("signedBy"):
        problems.append(f"{path}: signedBy is null - the director has not signed this list")

    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*", help="shotlist.json path(s); defaults to projects/*/shotlist.json")
    ap.add_argument("--schema", default=str(DEFAULT_SCHEMA))
    ap.add_argument("--script", default=None, help="optional script.json to cross-check lineId")
    ap.add_argument("--manifest", default=None, help="optional audio/manifest.json to cross-check measured WAV duration")
    ap.add_argument("--runtime", type=float, default=None)
    ap.add_argument("--allow-unsigned", action="store_true")
    args = ap.parse_args()

    try:
        schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"  FAIL  missing schema: {args.schema}")
        return 1

    script_lines = index_script_lines(Path(args.script)) if args.script else None
    manifest_lines = index_manifest_lines(Path(args.manifest)) if args.manifest else None

    if args.paths:
        files = [Path(p) for p in args.paths]
    else:
        files = sorted(
            p for p in (ROOT / "projects").glob("*/shotlist.json")
            if "_template" not in p.parts
        )

    if not files:
        print("  ok    no shotlist.json to check yet")
        return 0

    all_problems = []
    for path in files:
        s_lines = script_lines
        m_lines = manifest_lines
        if s_lines is None and (path.parent / "script.json").exists() and "_template" not in path.parts:
            s_lines = index_script_lines(path.parent / "script.json")
        if m_lines is None and (path.parent / "audio" / "manifest.json").exists():
            m_lines = index_manifest_lines(path.parent / "audio" / "manifest.json")

        errs = check_file(path, schema, s_lines, m_lines, args.runtime, args.allow_unsigned)
        if errs:
            all_problems.extend(errs)
            print(f"  FAIL  {path}")
        else:
            print(f"  ok    {path}")

    if all_problems:
        print()
        for err in all_problems:
            print(f"  {err}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())