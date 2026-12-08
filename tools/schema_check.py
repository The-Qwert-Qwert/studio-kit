#!/usr/bin/env python3
"""Minimal standard-library JSON Schema validator for studio-kit contracts.

Supports the Draft 2020-12 keywords used by shared/script.schema.json and
shared/shotlist.schema.json, and fails loudly on any unknown keyword so a
contract never quietly stops checking.
"""

import re

KNOWN_KEYWORDS = {
    "$schema", "$id", "$defs", "$ref", "title", "description",
    "type", "const", "enum", "pattern", "minLength",
    "minimum", "maximum", "exclusiveMinimum",
    "minItems", "maxItems", "items",
    "properties", "required", "additionalProperties",
}


def _matches_type(value, expected):
    if isinstance(expected, list):
        return any(_matches_type(value, t) for t in expected)
    if expected == "null":
        return value is None
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "string":
        return isinstance(value, str)
    if expected == "array":
        return isinstance(value, list)
    if expected == "object":
        return isinstance(value, dict)
    raise ValueError(f"unsupported type in schema: {expected}")


def _resolve_ref(ref, root_schema):
    if not ref.startswith("#/"):
        raise ValueError(f"unsupported external $ref: {ref}")
    node = root_schema
    for part in ref[2:].split("/"):
        node = node[part]
    return node


def validate_against_schema(value, schema, root_schema=None, path="$"):
    if root_schema is None:
        root_schema = schema
    errors = []

    if "$ref" in schema:
        target = _resolve_ref(schema["$ref"], root_schema)
        return validate_against_schema(value, target, root_schema, path)

    for key in schema:
        if key not in KNOWN_KEYWORDS:
            errors.append(
                f"{path}: schema keyword '{key}' is not supported - extend tools/schema_check.py"
            )

    if "const" in schema:
        if value != schema["const"] or type(value) is not type(schema["const"]):
            errors.append(f"{path}: must equal {schema['const']!r}, got {value!r}")
            return errors

    if "enum" in schema:
        if value not in schema["enum"]:
            errors.append(f"{path}: value {value!r} not in allowed enum {schema['enum']}")
            return errors

    if "type" in schema:
        if not _matches_type(value, schema["type"]):
            errors.append(f"{path}: expected type {schema['type']}, got {type(value).__name__}")
            return errors

    if isinstance(value, str):
        if "minLength" in schema and len(value) < schema["minLength"]:
            errors.append(f"{path}: string length {len(value)} < minLength {schema['minLength']}")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(f"{path}: {value!r} does not match pattern {schema['pattern']!r}")

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errors.append(f"{path}: {value} < minimum {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errors.append(f"{path}: {value} > maximum {schema['maximum']}")
        if "exclusiveMinimum" in schema and value <= schema["exclusiveMinimum"]:
            errors.append(f"{path}: {value} <= exclusiveMinimum {schema['exclusiveMinimum']}")

    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append(f"{path}: array length {len(value)} < minItems {schema['minItems']}")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errors.append(f"{path}: array length {len(value)} > maxItems {schema['maxItems']}")
        if "items" in schema and isinstance(schema["items"], dict):
            for idx, item in enumerate(value):
                errors.extend(
                    validate_against_schema(item, schema["items"], root_schema, f"{path}[{idx}]")
                )

    if isinstance(value, dict):
        props = schema.get("properties", {})
        for req in schema.get("required", []):
            if req not in value:
                errors.append(f"{path}: missing required property '{req}'")
        if schema.get("additionalProperties") is False:
            extra = sorted(k for k in value.keys() if k not in props)
            if extra:
                errors.append(f"{path}: unexpected properties {extra}")
        for key, prop_schema in props.items():
            if key in value:
                errors.extend(
                    validate_against_schema(value[key], prop_schema, root_schema, f"{path}.{key}")
                )

    return errors