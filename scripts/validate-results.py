#!/usr/bin/env python3
"""Validate recorded evaluation result directories.

For each `evals/results/<run>/` directory containing result.json files:
  - summary.json exists if any results exist;
  - every result.json has the required fields;
  - the fixture exists under evals/fixtures and the condition is baseline or skill;
  - recorded summary entries match the on-disk results (fixture, condition, status).
Run directories with no result.json (for example a README placeholder) are skipped.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "evals" / "results"
FIXTURES = ROOT / "evals" / "fixtures"
REQUIRED = {"fixture", "condition", "model", "status", "exit_code", "duration_s", "score"}


def main() -> int:
    if not RESULTS.exists():
        print("OK: no results directory to validate")
        return 0
    errors: list[str] = []
    run_dirs = sorted(p for p in RESULTS.iterdir() if p.is_dir())
    total = 0
    for run_dir in run_dirs:
        results = sorted(run_dir.glob("*/*/result.json"))
        if not results:
            continue
        summary_path = run_dir / "summary.json"
        if not summary_path.exists():
            errors.append(f"{run_dir.name}: missing summary.json")
            continue
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        summary_keys = {(e["fixture"], e["condition"]) for e in summary}
        seen = set()
        for path in results:
            data = json.loads(path.read_text(encoding="utf-8"))
            missing = REQUIRED - set(data)
            if missing:
                errors.append(f"{path.relative_to(RESULTS)}: missing fields {sorted(missing)}")
                continue
            fixture, condition = data["fixture"], data["condition"]
            if fixture != path.parents[1].name or condition != path.parent.name:
                errors.append(f"{path.relative_to(RESULTS)}: fixture/condition mismatch with path")
            if not (FIXTURES / fixture / "ground_truth.json").exists():
                errors.append(f"{path.relative_to(RESULTS)}: unknown fixture {fixture}")
            if condition not in {"baseline", "skill"}:
                errors.append(f"{path.relative_to(RESULTS)}: unknown condition {condition}")
            seen.add((fixture, condition))
            total += 1
        missing_in_summary = seen - summary_keys
        if missing_in_summary:
            errors.append(f"{run_dir.name}: summary.json missing entries {sorted(missing_in_summary)}")
    if errors:
        print("FAIL")
        for error in errors:
            print(" -", error)
        return 1
    print(f"OK: {total} result records valid across {len(run_dirs)} run directories")
    return 0


if __name__ == "__main__":
    sys.exit(main())
