#!/usr/bin/env python3
"""Re-apply run status classification to recorded results and rebuild summary.json.

Older runs recorded every non-zero CLI exit as "ok". This script re-evaluates each
result.json against its raw.txt using the same classification rules as run_eval.py,
so provider quota blocks are marked `blocked:provider_quota` without rerunning.

Usage: python3 evals/scripts/reclassify_status.py --run evals/results/<run>
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_eval import classify_status  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", required=True)
    args = parser.parse_args()
    run_dir = Path(args.run)
    if not run_dir.is_absolute():
        run_dir = (ROOT / run_dir).resolve()
    summary: list[dict] = []
    changed = 0
    for path in sorted(run_dir.glob("*/*/result.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        raw_path = path.parent / "raw.txt"
        raw = raw_path.read_text(encoding="utf-8") if raw_path.exists() else ""
        if data.get("status") == "ok":
            new_status = classify_status(data.get("exit_code"), raw)
            if new_status != "ok":
                data["status"] = new_status
                path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
                changed += 1
        score = data["score"]
        summary.append({
            "fixture": data["fixture"],
            "condition": data["condition"],
            "status": data["status"],
            "report_parsed": score["report_parsed"],
            "recall": score["recall"],
            "false_positives": score["false_positives"],
            "repair_success": score.get("repair_success"),
        })
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"reclassified {changed} result(s); wrote {run_dir.relative_to(ROOT)}/summary.json with {len(summary)} entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
