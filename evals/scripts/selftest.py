#!/usr/bin/env python3
"""Deterministic scorer self-test using synthetic perfect and empty reports."""
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import score_report  # noqa: E402

def synthetic_report(gt: dict) -> dict:
    return {"schema": "aia-report-v1", "status": "verified_fixed", "findings": [
        {
            "failure_id": d["failure_id"],
            "title": d["title"],
            "severity": d["severity"],
            "status": "confirmed",
            "file": d["file"],
            "line": d["line"],
            "evidence": "seeded evidence keywords: " + " ".join(d["keywords"]),
            "root_cause": "seeded defect",
            "repair": "minimal repair",
            "verification": "verify command passed",
        } for d in gt["defects"]
    ]}

def main() -> int:
    rows = []
    failures = []
    for fx in sorted((ROOT / "evals" / "fixtures").iterdir()):
        gt_file = fx / "ground_truth.json"
        if not gt_file.exists():
            continue
        gt = json.loads(gt_file.read_text(encoding="utf-8"))
        positive = gt["kind"] == "positive"
        good = score_report(synthetic_report(gt), gt, {"exit_code": 0 if positive else 0})
        empty = score_report({"findings": []}, gt, {"exit_code": 1 if positive else 0})
        if positive:
            if good["recall"] != 1.0 or good["precision"] != 1.0 or good["false_positives"] != 0:
                failures.append(f"{fx.name}: perfect report not scored perfectly: {good}")
            if empty["recall"] != 0.0 or empty["severity_weighted_recall"] != 0.0:
                failures.append(f"{fx.name}: empty report got credit")
        else:
            if good["negative_control_fpr"] != 0.0 or good["false_positives"] != 0:
                failures.append(f"{fx.name}: clean report counted as false positive")
            if empty["negative_control_fpr"] != 0.0:
                failures.append(f"{fx.name}: empty report got FP")
        rows.append(f"| {fx.name} | {gt['kind']} | {len(gt['defects'])} | {good['recall']} | {good['precision']} | {good['false_positives']} | {empty['recall']} |")
    print("| Fixture | Kind | Defects | Perfect recall | Perfect precision | Perfect FP | Empty-report recall |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for r in rows:
        print(r)
    if failures:
        print("\nFAIL:")
        for f in failures:
            print(" -", f)
        return 1
    print(f"\nOK: scorer self-test passed for {len(rows)} fixtures")
    return 0

if __name__ == "__main__":
    sys.exit(main())
