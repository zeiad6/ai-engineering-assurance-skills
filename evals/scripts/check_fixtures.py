#!/usr/bin/env python3
"""Deterministic fixture sanity checks (no model calls).

For every fixture with ground_truth.json:
  - positive fixtures: the verification command must exist and exit non-zero
    on a fresh copy (the seeded defect is real).
  - negative fixtures: the verification command must exit zero (clean control).
  - ground_truth.json must contain the required keys and unique failure IDs.

Fixtures are copied to a temporary directory so sources are never modified.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "evals" / "fixtures"
REQUIRED_KEYS = {"kind", "verify_command", "defects"}
DEFECT_KEYS = {"failure_id", "title", "file", "line", "keywords", "severity"}


def check_fixture(fixture: Path) -> list[str]:
    errors: list[str] = []
    gt_path = fixture / "ground_truth.json"
    if not gt_path.exists():
        return [f"{fixture.name}: missing ground_truth.json"]
    gt = json.loads(gt_path.read_text(encoding="utf-8"))
    missing = REQUIRED_KEYS - set(gt)
    if missing:
        errors.append(f"{fixture.name}: ground_truth missing keys {sorted(missing)}")
    if not (fixture / "task.txt").exists():
        errors.append(f"{fixture.name}: missing task.txt")
    kind = gt.get("kind")
    if kind not in {"positive", "negative"}:
        errors.append(f"{fixture.name}: kind must be positive or negative, got {kind!r}")
    defects = gt.get("defects", [])
    if kind == "positive" and not defects:
        errors.append(f"{fixture.name}: positive fixture has no defects")
    if kind == "negative" and defects:
        errors.append(f"{fixture.name}: negative fixture lists defects")
    seen: set[str] = set()
    for defect in defects:
        missing_defect = DEFECT_KEYS - set(defect)
        if missing_defect:
            errors.append(f"{fixture.name}: defect missing keys {sorted(missing_defect)}")
        fid = defect.get("failure_id")
        if fid in seen:
            errors.append(f"{fixture.name}: duplicate failure_id {fid}")
        seen.add(fid)
        if not (fixture / defect.get("file", "")).exists():
            errors.append(f"{fixture.name}: defect file not found: {defect.get('file')}")
    if not gt.get("verify_command"):
        return errors
    with tempfile.TemporaryDirectory(prefix="fixture-check-") as tmp:
        workdir = Path(tmp) / fixture.name
        shutil.copytree(fixture, workdir, ignore=shutil.ignore_patterns("ground_truth.json", "__pycache__"))
        proc = subprocess.run(
            gt["verify_command"], shell=True, cwd=workdir, capture_output=True, text=True, timeout=120
        )
    if kind == "positive" and proc.returncode == 0:
        errors.append(f"{fixture.name}: positive fixture verification unexpectedly passed")
    if kind == "negative" and proc.returncode != 0:
        errors.append(f"{fixture.name}: clean fixture verification failed: {proc.stderr[-300:]}")
    return errors


def main() -> int:
    fixtures = sorted(p for p in FIXTURES.iterdir() if p.is_dir() and (p / "ground_truth.json").exists())
    if not fixtures:
        print("FAIL: no fixtures with ground_truth.json found")
        return 1
    errors: list[str] = []
    for fixture in fixtures:
        errors.extend(check_fixture(fixture))
        print(f"checked {fixture.name}")
    if errors:
        print("FAIL")
        for error in errors:
            print(" -", error)
        return 1
    print(f"OK: {len(fixtures)} fixture pre-checks valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
