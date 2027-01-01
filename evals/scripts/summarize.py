#!/usr/bin/env python3
"""Render a Markdown summary of a recorded evaluation run directory.

Usage: python3 evals/scripts/summarize.py --run evals/results/<run>

Only recorded results are reported. Blocked runs (for example provider quota) are
listed separately and excluded from aggregate behavioural metrics.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "evals" / "results"
CONDITIONS = ("baseline", "skill")


def fmt(value, digits: int = 2) -> str:
    if value is None:
        return "—"
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, float):
        return f"{value:.{digits}f}"
    return str(value)


def load_results(run_dir: Path) -> list[dict]:
    rows = []
    for path in sorted(run_dir.glob("*/*/result.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["_path"] = str(path.relative_to(run_dir))
        rows.append(data)
    return rows


def is_valid(data: dict) -> bool:
    return data.get("status") == "ok" and data.get("exit_code") == 0


def aggregate(rows: list[dict]) -> list[dict]:
    summary = []
    for condition in CONDITIONS:
        valid = [r for r in rows if r["condition"] == condition and is_valid(r)]
        positives = [r["score"] for r in valid if r["score"]["kind"] == "positive"]
        negatives = [r["score"] for r in valid if r["score"]["kind"] == "negative"]
        parsed_pos = [s for s in positives if s["report_parsed"]]
        def mean(items: list, key: str):
            vals = [i[key] for i in items if i.get(key) is not None]
            return sum(vals) / len(vals) if vals else None
        summary.append({
            "condition": condition,
            "valid_runs": len(valid),
            "positive_runs": len(positives),
            "negative_runs": len(negatives),
            "recall": mean(positives, "recall"),
            "precision": mean(parsed_pos, "precision"),
            "severity_weighted_recall": mean(positives, "severity_weighted_recall"),
            "repairs": sum(1 for s in positives if s.get("repair_success")),
            "negative_fpr": mean(negatives, "negative_control_fpr"),
            "negative_fp_findings": sum(s.get("false_positives", 0) for s in negatives),
        })
    return summary


def render(run_dir: Path) -> str:
    rows = load_results(run_dir)
    if not rows:
        return f"# Evaluation Summary\n\nNo results found in `{run_dir.relative_to(ROOT)}`.\n"
    model = rows[0].get("model", "unknown")
    lines: list[str] = []
    lines.append("# Evaluation Summary")
    lines.append("")
    lines.append(f"- **Run directory:** `{run_dir.relative_to(ROOT)}`")
    lines.append(f"- **Model:** `{model}`")
    lines.append(f"- **Fixtures:** {len({r['fixture'] for r in rows})}")
    lines.append(f"- **Conditions:** baseline (task prompt only), skill (orchestrator + routed specialist skills)")
    lines.append("- **Scorer:** `evals/scripts/score.py` (fixed metrics; see `docs/EVALUATION_METHODOLOGY.md`)")
    lines.append("")
    lines.append("## Runs by fixture")
    lines.append("")
    lines.append("| Fixture | Kind | Condition | Status | Report parsed | Confirmed findings | Recall | Precision | Severity-weighted recall | False positives | Repair verified |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for r in rows:
        s = r["score"]
        lines.append(
            f"| {r['fixture']} | {s['kind']} | {r['condition']} | {r['status']} | "
            f"{fmt(s['report_parsed'])} | {s['findings_confirmed']} | {fmt(s['recall'])} | "
            f"{fmt(s['precision'])} | {fmt(s['severity_weighted_recall'])} | "
            f"{fmt(s['false_positives'])} | {fmt(s.get('repair_success'))} |"
        )
    lines.append("")
    blocked = [r for r in rows if not is_valid(r)]
    if blocked:
        lines.append("## Blocked / invalid runs (excluded from aggregates)")
        lines.append("")
        lines.append("| Fixture | Condition | Status | Exit code | Duration (s) | Note |")
        lines.append("| --- | --- | --- | --- | --- | --- |")
        for r in blocked:
            note = "provider quota/rate limit" if r["status"] == "blocked:provider_quota" else "run did not complete"
            lines.append(
                f"| {r['fixture']} | {r['condition']} | {r['status']} | {r['exit_code']} | "
                f"{r['duration_s']} | {note} |"
            )
        lines.append("")
    lines.append("## Aggregate metrics (valid runs only)")
    lines.append("")
    lines.append("| Condition | Valid runs | Positive runs | Negative runs | Mean recall | Mean precision | Mean severity-weighted recall | Repairs verified | Negative-control FPR | Negative confirmed findings |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for row in aggregate(rows):
        lines.append(
            f"| {row['condition']} | {row['valid_runs']} | {row['positive_runs']} | {row['negative_runs']} | "
            f"{fmt(row['recall'])} | {fmt(row['precision'])} | {fmt(row['severity_weighted_recall'])} | "
            f"{row['repairs']} | {fmt(row['negative_fpr'])} | {row['negative_fp_findings']} |"
        )
    lines.append("")
    lines.append("Aggregates use only rows with status `ok`. Mean recall and severity-weighted recall average "
                 "over valid positive runs (an unparsed report scores 0.0 in its row); mean precision averages "
                 "over valid positive runs with a parsed report. Repair verified means the fixture verification "
                 "command exited 0 after the agent run; it exited non-zero before the run on positive fixtures. "
                 "Metric columns in blocked rows show the values recorded at run time and are not aggregated.")
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append("- One run per fixture and condition; sampling variance is not estimated.")
    lines.append("- Blocked runs are excluded from aggregates and never counted as passes or detection failures.")
    lines.append("- Raw transcripts, parsed reports, pre/post verification outputs, and scores are stored next to "
                 "each `result.json` in the run directory.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", required=True)
    args = parser.parse_args()
    run_dir = Path(args.run)
    if not run_dir.is_absolute():
        run_dir = (ROOT / run_dir).resolve()
    print(render(run_dir), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
