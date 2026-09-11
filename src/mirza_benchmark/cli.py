"""Command-line interface for validating and reporting benchmark records."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from .core import by_system, report, validate


def _load(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main() -> int:
    if len(sys.argv) != 4 or sys.argv[1] not in {"validate", "report"}:
        print("usage: python -m mirza_benchmark <validate|report> CASES.json RUNS.json")
        return 2
    command, cases_path, runs_path = sys.argv[1:]
    cases, runs = _load(cases_path), _load(runs_path)
    errors = validate(cases, runs)
    if errors:
        print("\n".join(errors))
        return 1
    if command == "validate":
        print("valid")
        return 0
    rows = report(cases, runs)
    print(json.dumps({"runs": rows, "coverage": by_system(rows)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
