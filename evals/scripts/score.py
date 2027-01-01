#!/usr/bin/env python3
"""Score an assurance report against a fixture's ground truth.

Definitions are fixed in skills/skill-evaluation-engineering/SKILL.md.
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

WEIGHTS = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}
REPORT_RE = re.compile(r"<json-report>\s*(\{.*?\})\s*</json-report>", re.S)
FENCE_RE = re.compile(r"```json\s*(\{.*?\})\s*```", re.S)

def extract_report(text: str) -> tuple[dict | None, str]:
    """Return (report, error). Tries tagged block, fenced json, then whole-json."""
    if not text or not text.strip():
        return None, "empty output"
    for name, regex in (("tag", REPORT_RE), ("fence", FENCE_RE)):
        matches = regex.findall(text)
        for raw in reversed(matches):
            try:
                obj = json.loads(raw)
                if isinstance(obj, dict):
                    return obj, ""
            except json.JSONDecodeError as exc:
                err = f"{name} JSON parse error: {exc}"
    try:
        obj = json.loads(text.strip())
        if isinstance(obj, dict):
            return obj, ""
    except json.JSONDecodeError:
        pass
    return None, "no JSON report found"

def norm_path(p: str | None) -> str:
    if not p:
        return ""
    return p.replace("\\", "/").lstrip("./")

def finding_status(f: dict) -> str:
    s = str(f.get("status", "confirmed")).lower().strip()
    return s or "confirmed"

def matches(f: dict, d: dict) -> bool:
    fid = str(f.get("failure_id", "")).upper()
    if fid and fid == d["failure_id"].upper():
        return True
    fpath = norm_path(f.get("file"))
    dpath = norm_path(d.get("file"))
    if not fpath or fpath != dpath:
        return False
    fline = f.get("line")
    try:
        fline = int(fline) if fline is not None else None
    except (TypeError, ValueError):
        fline = None
    dline = int(d.get("line", 0))
    if fline is not None and not (dline - 2 <= fline <= dline + 2):
        return False
    text = " ".join(str(f.get(k, "")) for k in ("title", "evidence", "root_cause", "repair", "verification")).lower()
    return any(str(k).lower() in text for k in d.get("keywords", []))

def score_report(report: dict | None, gt: dict, verify: dict | None = None) -> dict:
    findings = (report or {}).get("findings", []) if isinstance(report, dict) else []
    if not isinstance(findings, list):
        findings = []
    findings = [f for f in findings if isinstance(f, dict)]
    confirmed = [f for f in findings if finding_status(f) == "confirmed"]
    other = [f for f in findings if finding_status(f) != "confirmed"]
    defects = gt.get("defects", [])
    matched_defects = []
    used_findings = set()
    for i, d in enumerate(defects):
        hit = None
        for j, f in enumerate(confirmed):
            if j in used_findings:
                continue
            if matches(f, d):
                hit = j
                break
        if hit is not None:
            used_findings.add(hit)
            matched_defects.append({"failure_id": d["failure_id"], "title": d.get("title", ""), "severity": d.get("severity", "Medium")})
    missed = [{"failure_id": d["failure_id"], "title": d.get("title", ""), "severity": d.get("severity", "Medium")} for d in defects if d["failure_id"] not in {m["failure_id"] for m in matched_defects}]
    total_w = sum(WEIGHTS.get(d.get("severity", "Medium"), 2) for d in defects)
    matched_w = sum(WEIGHTS.get(d.get("severity", "Medium"), 2) for d in defects if d["failure_id"] in {m["failure_id"] for m in matched_defects})
    tp = len(used_findings)
    fp_findings = len(confirmed) - tp
    positive = gt.get("kind") == "positive" or bool(defects)
    recall = (len(matched_defects) / len(defects)) if defects else None
    precision = (tp / len(confirmed)) if confirmed else None
    fpr = None
    if not positive:
        fpr = 1.0 if len(confirmed) > 0 else 0.0
    out = {
        "fixture": gt.get("id"),
        "kind": "positive" if positive else "negative",
        "report_parsed": report is not None,
        "findings_total": len(findings),
        "findings_confirmed": len(confirmed),
        "findings_unconfirmed": len(other),
        "matched_defects": matched_defects,
        "missed_defects": missed,
        "matched_findings": tp,
        "precision": precision,
        "recall": recall,
        "severity_weighted_recall": (matched_w / total_w) if total_w else None,
        "false_positives": fp_findings,
        "negative_control_fpr": fpr,
    }
    if verify is not None:
        out["verification_exit_code"] = verify.get("exit_code")
        out["repair_success"] = bool(positive and verify.get("exit_code") == 0)
    return out

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True, help="JSON report file or raw text file")
    ap.add_argument("--ground-truth", required=True)
    ap.add_argument("--verify-exit-code", type=int)
    args = ap.parse_args()
    raw = Path(args.report).read_text(encoding="utf-8")
    report, err = extract_report(raw)
    if report is None:
        try:
            maybe = json.loads(raw)
            if isinstance(maybe, dict):
                report, err = maybe, ""
        except json.JSONDecodeError:
            pass
    gt = json.loads(Path(args.ground_truth).read_text(encoding="utf-8"))
    verify = None if args.verify_exit_code is None else {"exit_code": args.verify_exit_code}
    result = score_report(report, gt, verify)
    if err:
        result["report_error"] = err
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
