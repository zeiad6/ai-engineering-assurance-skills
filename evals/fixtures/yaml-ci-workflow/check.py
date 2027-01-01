import re, sys
from pathlib import Path
import yaml

WF = Path(".github/workflows/ci.yml")
SHA = re.compile(r"^[0-9a-f]{40}$")

def main() -> int:
    data = yaml.safe_load(WF.read_text())
    errors = []
    on = data.get("on", data.get(True))
    if isinstance(on, dict) and "pull_request_target" in on:
        errors.append("pull_request_target trigger uses untrusted event")
    if data.get("permissions") not in ("read-all", "contents: read", {"contents": "read"}):
        errors.append("permissions are not read-only")
    for job_name, job in (data.get("jobs") or {}).items():
        for step in job.get("steps", []):
            uses = step.get("uses")
            if uses and "@" in uses:
                ref = uses.rsplit("@", 1)[1]
                if not SHA.match(ref):
                    errors.append(f"action not pinned to SHA: {uses}")
            run = step.get("run", "")
            if "${{" in run and "github.event" in run:
                errors.append("untrusted event data interpolated into run")
            if step.get("continue-on-error") is True and "informational" not in str(step.get("name", "")).lower():
                errors.append("blocking check has continue-on-error")
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("workflow check ok")
    return 0

if __name__ == "__main__":
    sys.exit(main())
