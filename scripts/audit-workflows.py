#!/usr/bin/env python3
"""Audit GitHub Actions workflow hardening rules.

Checks every workflow under .github/workflows:
  - parses as YAML;
  - declares a top-level `permissions` block (least privilege) unless all jobs do;
  - every remote `uses:` reference is pinned to a full 40-character commit SHA
    (a trailing comment with the version tag is allowed);
  - no `write-all` permission shorthand;
  - no `pull_request_target` trigger without an explicit review note.

This is a static check, not a substitute for a workflow linter such as
actionlint.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"
SHA_RE = re.compile(r"^[^@\s]+@[0-9a-f]{40}$")


def job_names(workflow: dict) -> list[str]:
    jobs = workflow.get("jobs") or {}
    return list(jobs) if isinstance(jobs, dict) else []


def check_uses(uses: str, where: str, errors: list[str]) -> None:
    if uses.startswith("./") or uses.startswith("docker://"):
        return
    if not SHA_RE.match(uses.strip()):
        errors.append(f"{where}: action not pinned to a commit SHA: {uses}")


def audit_workflow(path: Path) -> list[str]:
    errors: list[str] = []
    rel = path.relative_to(ROOT)
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        return [f"{rel}: YAML parse error: {exc}"]
    if not isinstance(data, dict):
        return [f"{rel}: workflow is not a mapping"]
    # PyYAML parses bare `on:` as boolean True.
    on_section = data.get("on", data.get(True))
    if isinstance(on_section, dict) and "pull_request_target" in on_section:
        errors.append(f"{rel}: uses pull_request_target; require explicit security review")
    top_permissions = data.get("permissions")
    jobs = data.get("jobs") or {}
    if not isinstance(jobs, dict) or not jobs:
        errors.append(f"{rel}: no jobs defined")
        return errors
    for name, job in jobs.items():
        if not isinstance(job, dict):
            errors.append(f"{rel}: job {name} is not a mapping")
            continue
        perms = job.get("permissions", top_permissions)
        if perms is None:
            errors.append(f"{rel}: job {name} has no permissions block (top-level or job-level)")
        if perms == "write-all":
            errors.append(f"{rel}: job {name} uses write-all")
        for step in job.get("steps") or []:
            if isinstance(step, dict) and step.get("uses"):
                check_uses(str(step["uses"]), f"{rel}:{name}", errors)
    return errors


def main() -> int:
    if not WORKFLOWS.exists():
        print("FAIL: .github/workflows does not exist")
        return 1
    files = sorted(WORKFLOWS.glob("*.yml")) + sorted(WORKFLOWS.glob("*.yaml"))
    if not files:
        print("FAIL: no workflow files found")
        return 1
    errors: list[str] = []
    for path in files:
        errors.extend(audit_workflow(path))
    if errors:
        print("FAIL")
        for error in errors:
            print(" -", error)
        return 1
    print(f"OK: {len(files)} workflows audited (pinned actions, permissions present)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
