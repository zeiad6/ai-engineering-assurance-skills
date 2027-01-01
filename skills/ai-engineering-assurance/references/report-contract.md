# Assurance Report Contract

The orchestrator reports in Markdown in conversation and, when an automated harness asks for it,
writes the same content as JSON.

## JSON shape

```json
{
  "schema": "aia-report-v1",
  "task": "one-sentence restatement of the request",
  "status": "verified_fixed | confirmed_not_fixed | inconclusive | not_applicable | blocked",
  "findings": [
    {
      "failure_id": "F-API-01",
      "title": "short defect name",
      "severity": "Critical | High | Medium | Low",
      "status": "confirmed | probable | unverified",
      "file": "relative/path.py",
      "line": 42,
      "evidence": "exact observed text or command result (no secrets)",
      "root_cause": "causal explanation",
      "repair": "what was changed, or what should be changed",
      "verification": "command run and observed result"
    }
  ],
  "checks": [
    {"command": "pytest -q", "exit_code": 0, "summary": "12 passed in 0.4s"}
  ],
  "changes": [
    {"file": "relative/path.py", "requirement": "which requirement it serves"}
  ],
  "unresolved": ["items that are blocked or unverified"]
}
```

## Rules

- `findings` may be empty, but then the report must explain why no defect exists with the checks
  that were run.
- `failure_id` uses taxonomy IDs when known; otherwise a short local ID starting with `LOCAL-`.
- `evidence` never includes secrets, tokens, or full personal data.
- A finding is `confirmed` only when the evidence demonstrates the defect; hypotheses are
  `probable` or `unverified`.
- On a clean codebase, report no confirmed findings; do not invent issues to appear thorough.

## Markdown mirror

Conversation reports use the same fields as a table:

| ID | Severity | Status | Location | Evidence | Action |
| --- | --- | --- | --- | --- | --- |
