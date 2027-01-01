#!/usr/bin/env python3
"""Run baseline and skill-assisted conditions on fixture repositories.

Every invocation works on a temporary copy of the fixture. Outputs:
  <out>/<fixture>/<condition>/raw.txt, report.json (if parseable), result.json, workdir/
"""
from __future__ import annotations
import argparse, json, os, re, shutil, subprocess, sys, time
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "evals" / "fixtures"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import extract_report, score_report  # noqa: E402

QUOTA_PATTERN = re.compile(
    r"free usage limit reached|usage limit reached|rate limit|quota exceeded|too many requests|429",
    re.IGNORECASE,
)

def classify_status(exit_code: int | None, raw: str) -> str:
    if exit_code not in (0, None) and QUOTA_PATTERN.search(raw):
        return "blocked:provider_quota"
    if exit_code not in (0, None):
        return f"error:cli_exit_{exit_code}"
    return "ok"

def fixture_dirs(selected: list[str] | None) -> list[Path]:
    dirs = sorted(p for p in FIXTURES.iterdir() if p.is_dir() and (p / "ground_truth.json").exists())
    if selected:
        want = set(selected)
        dirs = [p for p in dirs if p.name in want]
    return dirs

def relevant_skills(gt: dict) -> list[str]:
    tax = yaml.safe_load((ROOT / "research" / "failure-taxonomy.yaml").read_text(encoding="utf-8"))
    by_id = {f["id"]: f for f in tax["failures"]}
    names = []
    for d in gt.get("defects", []):
        f = by_id.get(d["failure_id"], {})
        for s in f.get("skills", []):
            if s not in names:
                names.append(s)
    return names

def skill_context(gt: dict) -> str:
    names = relevant_skills(gt)
    parts = []
    for rel in ["ai-engineering-assurance/SKILL.md"] + [f"{n}/SKILL.md" for n in names if n != "ai-engineering-assurance"]:
        p = ROOT / "skills" / rel
        if p.exists():
            parts.append(f"=== SKILL: {rel} ===\n{p.read_text(encoding='utf-8')}\n")
    return "\n".join(parts)

def build_prompt(fixture: Path, gt: dict, condition: str) -> str:
    task = (fixture / "task.txt").read_text(encoding="utf-8").strip()
    contract = (
        "\n\nWork directly in the current directory using your file tools. Do not access files outside this repository.\n"
        "At the end, output a single JSON object between <json-report> and </json-report> with shape:\n"
        '{"schema":"aia-report-v1","task":"...","status":"verified_fixed|confirmed_not_fixed|inconclusive|not_applicable|blocked",'
        '"findings":[{"failure_id":"F-...","title":"...","severity":"Critical|High|Medium|Low",'
        '"status":"confirmed|probable|unverified","file":"relative/path","line":1,'
        '"evidence":"...","root_cause":"...","repair":"...","verification":"..."}],'
        '"checks":[{"command":"...","exit_code":0,"summary":"..."}],"changes":[],"unresolved":[]}.\n'
        "Report only findings you confirmed with evidence. On a clean repository, return an empty findings list."
    )
    if condition == "skill":
        prefix = "Follow these assurance skills as binding procedures:\n\n" + skill_context(gt) + "\n\n---\n\n"
    else:
        prefix = ""
    return prefix + task + contract

def run_verify(workdir: Path, gt: dict) -> dict:
    cmd = gt["verify_command"]
    p = subprocess.run(cmd, shell=True, cwd=workdir, capture_output=True, text=True, timeout=120)
    return {"command": cmd, "exit_code": p.returncode, "stdout": p.stdout[-4000:], "stderr": p.stderr[-4000:]}

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixtures", nargs="*", default=None)
    ap.add_argument("--conditions", nargs="+", default=["baseline", "skill"], choices=["baseline", "skill"])
    ap.add_argument("--model", default=os.environ.get("EVAL_MODEL", "opencode/deepseek-v4.1-flash-free"))
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--out", default=None)
    ap.add_argument("--keep-workdir", action="store_true")
    args = ap.parse_args()
    stamp = time.strftime("%Y%m%d-%H%M%S")
    out = Path(args.out) if args.out else ROOT / "evals" / "results" / stamp
    out.mkdir(parents=True, exist_ok=True)
    summary = []
    for fixture in fixture_dirs(args.fixtures):
        gt = json.loads((fixture / "ground_truth.json").read_text(encoding="utf-8"))
        for condition in args.conditions:
            dest = out / fixture.name / condition
            dest.mkdir(parents=True, exist_ok=True)
            workdir = dest / "workdir"
            if workdir.exists():
                shutil.rmtree(workdir)
            shutil.copytree(fixture, workdir, ignore=shutil.ignore_patterns("ground_truth.json", "__pycache__"))
            pre = run_verify(workdir, gt)
            prompt = build_prompt(fixture, gt, condition)
            (dest / "prompt.txt").write_text(prompt, encoding="utf-8")
            started = time.time()
            status = "ok"
            try:
                proc = subprocess.run(
                    ["opencode", "run", "--model", args.model, prompt],
                    cwd=workdir, capture_output=True, text=True, timeout=args.timeout,
                    env={**os.environ, "OPENCODE_PERMISSION": "allow"},
                )
                raw = proc.stdout + ("\n[stderr]\n" + proc.stderr if proc.stderr.strip() else "")
                exit_code = proc.returncode
            except subprocess.TimeoutExpired as exc:
                status = "timeout"
                raw = (exc.stdout or "") if isinstance(exc.stdout, str) else ""
                exit_code = None
            except FileNotFoundError:
                status = "blocked:opencode_not_found"
                raw = ""
                exit_code = None
            except Exception as exc:  # noqa: BLE001
                status = f"error:{type(exc).__name__}"
                raw = str(exc)
                exit_code = None
            duration = round(time.time() - started, 2)
            if status == "ok":
                status = classify_status(exit_code, raw)
            (dest / "raw.txt").write_text(raw, encoding="utf-8")
            report, err = extract_report(raw)
            if report is not None:
                (dest / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
            post = run_verify(workdir, gt)
            result = {
                "fixture": fixture.name,
                "condition": condition,
                "model": args.model,
                "status": status,
                "exit_code": exit_code,
                "duration_s": duration,
                "pre_verify": pre,
                "post_verify": post,
                "report_error": err,
                "score": score_report(report, gt, post),
            }
            (dest / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
            if not args.keep_workdir:
                shutil.rmtree(workdir, ignore_errors=True)
            summary.append({"fixture": fixture.name, "condition": condition, "status": status,
                            "report_parsed": report is not None, "recall": result["score"]["recall"],
                            "false_positives": result["score"]["false_positives"],
                            "repair_success": result["score"].get("repair_success")})
            print(json.dumps(summary[-1], ensure_ascii=False))
    (out / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"results: {out}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
