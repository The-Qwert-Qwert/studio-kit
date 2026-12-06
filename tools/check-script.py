#!/usr/bin/env python3
"""Validate a script.json against shared/script.schema.json.

Standard library only, on purpose: REQUIREMENTS.md promises a collaborator needs no
install, and pip is not part of this workflow.

Usage:
    python3 tools/check-script.py projects/ep01/script.json
    python3 tools/check-script.py            # every projects/*/script.json
    python3 tools/check-script.py --schema shared/script.schema.json FILE...

Exits 0 when every file is valid, 1 otherwise. `projects/_template/` is skipped: it is a
shape, and its placeholders are deliberately not valid values.

This is a subset validator, not a JSON Schema implementation: it covers exactly the
keywords the two contract files use (type, const, enum, pattern, minLength, minimum,
maximum, exclusiveMinimum, minItems, maxItems, items, properties, required,
additionalProperties, $ref within the same document). A keyword it does not know is
reported, never silently ignored - a contract that quietly stops checking is worse than
one that fails.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SCHEMA = ROOT / "shared" / "script.schema.json"

KNOWN_KEYWORDS = {
    "$schema", "$id", "$defs", "$ref", "title", "description",
    "type", "const", "enum", "pattern", "minLength",
    "minimum", "maximum", "exclusiveMinimum",
    "minItems", "maxItems", "items",
    "properties", "required", "additionalProperties",
}


class Validator:
    def __init__(self, schema: dict):
        self.schema = schema
        self.errors: list[str] = []

    def fail(self, path: str, message: str) -> None:
        self.errors.append(f"{path or '$'}: {message}")

    def resolve(self, node: dict) -> dict:
        ref = node.get("$ref")
        if not ref:
            return node
        if not ref.startswith("#/"):
            raise SystemExit(f"unsupported $ref (only local refs): {ref}")
        target = self.schema
        for part in ref[2:].split("/"):
            target = target[part]
        return target

    def validate(self, value, node: dict, path: str = "") -> None:
        node = self.resolve(node)

        for key in node:
            if key not in KNOWN_KEYWORDS:
                self.fail(path, f"schema keyword '{key}' is not supported by this checker - "
                                "extend tools/check-script.py instead of ignoring it")

        if "const" in node and value != node["const"]:
            self.fail(path, f"must be {node['const']!r}, got {value!r}")
            return

        if "enum" in node and value not in node["enum"]:
            allowed = ", ".join(repr(v) for v in node["enum"])
            self.fail(path, f"{value!r} is not one of: {allowed}")
            return

        expected = node.get("type")
        if expected is not None and not self.is_type(value, expected):
            self.fail(path, f"expected {expected}, got {type(value).__name__}")
            return

        if isinstance(value, str):
            if "minLength" in node and len(value) < node["minLength"]:
                self.fail(path, f"shorter than {node['minLength']} characters")
            if "pattern" in node and not re.search(node["pattern"], value):
                self.fail(path, f"{value!r} does not match {node['pattern']}")

        if isinstance(value, (int, float)) and not isinstance(value, bool):
            if "minimum" in node and value < node["minimum"]:
                self.fail(path, f"{value} is below the minimum {node['minimum']}")
            if "maximum" in node and value > node["maximum"]:
                self.fail(path, f"{value} is above the maximum {node['maximum']}")
            if "exclusiveMinimum" in node and value <= node["exclusiveMinimum"]:
                self.fail(path, f"{value} must be greater than {node['exclusiveMinimum']}")

        if isinstance(value, list):
            if "minItems" in node and len(value) < node["minItems"]:
                self.fail(path, f"needs at least {node['minItems']} item(s), has {len(value)}")
            if "maxItems" in node and len(value) > node["maxItems"]:
                self.fail(path, f"allows at most {node['maxItems']} item(s), has {len(value)}")
            if "items" in node:
                for index, item in enumerate(value):
                    self.validate(item, node["items"], f"{path}[{index}]")

        if isinstance(value, dict):
            for name in node.get("required", []):
                if name not in value:
                    self.fail(path, f"missing required property '{name}'")
            properties = node.get("properties", {})
            if node.get("additionalProperties") is False:
                for name in value:
                    if name not in properties:
                        self.fail(path, f"unexpected property '{name}'")
            for name, sub in properties.items():
                if name in value:
                    self.validate(value[name], sub, f"{path}.{name}" if path else name)

    @staticmethod
    def is_type(value, expected: str) -> bool:
        if expected == "object":
            return isinstance(value, dict)
        if expected == "array":
            return isinstance(value, list)
        if expected == "string":
            return isinstance(value, str)
        if expected == "integer":
            return isinstance(value, int) and not isinstance(value, bool)
        if expected == "number":
            return isinstance(value, (int, float)) and not isinstance(value, bool)
        if expected == "boolean":
            return isinstance(value, bool)
        raise SystemExit(f"unsupported type in schema: {expected}")


def check_file(path: Path, schema: dict) -> list[str]:
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{path}: not valid JSON - {exc}"]
    validator = Validator(schema)
    validator.validate(document, schema)
    return [f"{path}: {error}" for error in validator.errors]


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:]]
    schema_path = DEFAULT_SCHEMA
    if "--schema" in args:
        index = args.index("--schema")
        schema_path = Path(args[index + 1])
        del args[index:index + 2]

    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    if args:
        files = [Path(a) for a in args]
    else:
        files = sorted(p for p in (ROOT / "projects").glob("*/script.json")
                       if "_template" not in p.parts)

    if not files:
        print("  ok    no script.json to check yet")
        return 0

    problems: list[str] = []
    for path in files:
        errors = check_file(path, schema)
        if errors:
            problems.extend(errors)
            print(f"  FAIL  {path}")
        else:
            print(f"  ok    {path}")

    if problems:
        print()
        for problem in problems:
            print(f"  {problem}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
