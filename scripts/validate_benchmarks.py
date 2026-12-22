#!/usr/bin/env python3
"""Validate benchmark fixtures; does not run or grade models."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def validate(path):
    errors = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"Invalid JSON: {exc}"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        return errors + ["cases must be a nonempty list"]
    ids = set()
    for i, case in enumerate(cases):
        if not isinstance(case, dict):
            errors.append(f"case {i} is not an object")
            continue
        ident = case.get("id")
        if not isinstance(ident, str) or not re.fullmatch(r"KB-\\d{3}", ident):
            errors.append(f"case {i}: invalid id")
        elif ident in ids:
            errors.append(f"case {i}: duplicate id")
        ids.add(ident)
        for field in ("area", "prompt", "expected"):
            if not isinstance(case.get(field), str) or not case[field].strip():
                errors.append(f"case {i}: invalid {field}")
        rubric = case.get("rubric")
        if not isinstance(rubric, list) or not rubric or not all(isinstance(x, str) and x.strip() for x in rubric):
            errors.append(f"case {i}: invalid rubric")
        if case.get("risk") not in ("low", "medium", "high"):
            errors.append(f"case {i}: invalid risk")
    return errors

if __name__ == "__main__":
    failures = validate(ROOT / "benchmarks/tasks.json")
    for item in failures:
        print("ERROR:", item)
    print(f"Benchmark fixture validation: {'PASS' if not failures else 'FAIL'}")
    sys.exit(bool(failures))
