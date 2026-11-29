#!/usr/bin/env python3
"""Validate the machine-readable resource catalog."""

import json
import sys
from pathlib import Path
from urllib.parse import urlparse

REQUIRED_RESOURCE_FIELDS = {
    "name",
    "url",
    "category",
    "goals",
    "access",
    "best_for",
    "notes",
}


def fail(message):
    print(f"invalid catalog: {message}", file=sys.stderr)
    return 1


def main():
    path = Path(__file__).resolve().parents[1] / "resources.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return fail(f"cannot parse resources.json: {exc}")

    categories = set(data.get("categories", []))
    resources = data.get("resources")
    if not categories:
        return fail("categories must be a non-empty list")
    if not isinstance(resources, list) or not resources:
        return fail("resources must be a non-empty list")

    names = set()
    for index, item in enumerate(resources, 1):
        missing = REQUIRED_RESOURCE_FIELDS.difference(item)
        if missing:
            return fail(f"resource {index} missing fields: {sorted(missing)}")

        name = item["name"].strip()
        if not name:
            return fail(f"resource {index} has empty name")
        if name.lower() in names:
            return fail(f"duplicate resource name: {name}")
        names.add(name.lower())

        parsed = urlparse(item["url"])
        if parsed.scheme not in {"https", "http"} or not parsed.netloc:
            return fail(f"{name} has invalid url")
        if item["category"] not in categories:
            return fail(f"{name} uses unknown category {item['category']!r}")
        if not isinstance(item["goals"], list) or not all(item["goals"]):
            return fail(f"{name} goals must be a non-empty list")
        minimums = {"access": 3, "best_for": 12, "notes": 12}
        for field, minimum in minimums.items():
            if len(item[field].strip()) < minimum:
                return fail(f"{name} field {field} is too short to be useful")

    print(f"catalog ok: {len(resources)} resources across {len(categories)} categories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
