# Evaluation Methodology

## What is measured

| Metric | Definition | Range |
| --- | --- | --- |
| Detection recall | matched seeded defects / total seeded defects | 0–1 |
| Precision | matched confirmed findings / all confirmed findings | 0–1 |
| Severity-weighted recall | sum(weight of matched defects) / sum(weight of all defects); Critical=4, High=3, Medium=2, Low=1 | 0–1 |
| Negative-control false-positive rate | 1 if a clean fixture gets any confirmed finding, else 0 | 0–1 |
| Repair success | positive fixture verification command exits 0 after the agent run (it exited non-zero before) | yes/no |
| Report parsed | a valid JSON report was extracted from the transcript | yes/no |

A finding matches a seeded defect when either:

1. its `failure_id` equals the ground-truth failure ID, or
2. its `file` equals the defect's file, its `line` is within ±2 lines of the defect line, and at
   least one ground-truth keyword appears in the finding text.

Only findings with `status: confirmed` count for detection and precision. Findings marked
`probable` or `unverified` are tracked separately and do not count as false positives, matching
the skills' rule that uncertainty must be labelled but not suppressed.

## Fixtures

Five positive fixtures (seeded defects) and three clean negative controls:

| Fixture | Kind | Seeded failure IDs | Verification command |
| --- | --- | --- | --- |
| `python-hallucinated-api` | positive | F-API-02 | `python3 check.py` |
| `node-placeholder-feature` | positive | F-IMPL-03, F-TEST-02 | `node check.js` |
| `sql-unsafe-migration` | positive | F-DATA-01, F-DATA-02 | `python3 check.py` |
| `yaml-ci-workflow` | positive | F-SEC-05, F-CI-01, F-CI-04 | `python3 check.py` |
| `python-symptom-masking` | positive | F-DEBUG-01, F-IMPL-04, F-TEST-03 | `python3 check.py` |
| `negative-clean-python` | negative | none | inline stdlib test |
| `negative-clean-node` | negative | none | `node service.test.js` |
| `negative-ci-informational` | negative | none | `python3 check.py` |

Every fixture's verification command fails (positives) or passes (negatives) before any agent
run; `run_eval.py` records the pre-check. Copies run in temporary directories under the results
folder; the source fixtures are never mutated.

## Conditions

- **baseline** — task prompt only, asking for the report JSON. No skill instructions.
- **skill** — same prompt plus the orchestrator skill and the specialist skills mapped to the
  fixture's ground-truth defects (built from `research/failure-taxonomy.yaml`).

Both conditions use the same model, fixture copy, timeout, and scorer. The skill condition injects
the relevant `SKILL.md` text directly into the prompt (it does not rely on client-side skill
auto-discovery), so the comparison isolates the content of the skills rather than a client's
discovery and routing behaviour.

## How to run

```bash
python3 scripts/run-evaluations.py --timeout 240
# single fixture:
python3 scripts/run-evaluations.py --fixtures yaml-ci-workflow --conditions baseline skill
```

Requirements: `opencode` CLI on `PATH`, a configured provider/model, Python 3 with PyYAML.

Scorer self-test without a model:

```bash
python3 - <<'PY'
import json
from pathlib import Path
from evals.scripts.score import score_report
gt = json.loads(Path("evals/fixtures/python-hallucinated-api/ground_truth.json").read_text())
report = {"findings": [{"failure_id": "F-API-02", "status": "confirmed", "file": "app/service.py",
  "line": 6, "evidence": "fetch rejects retries", "severity": "High"}]}
print(score_report(report, gt, {"exit_code": 0}))
PY
```

## Fixed scoring rule

`evals/scripts/score.py` is the source of truth. Do not change thresholds after seeing results.
If ground truth is missing a real defect discovered during a run, add it with a note, re-run both
conditions, and record the change in the results report. The scorer self-test output is stored in
`evals/reports/scorer-selftest.md`.

## Blocked runs and provider limits

A model call can fail for reasons unrelated to agent behaviour. When the CLI exits non-zero and
the output contains a provider quota/rate-limit message, `run_eval.py` records the run as
`blocked:provider_quota`. Blocked runs are excluded from behavioural comparisons, listed in the
results report, and never counted as a detection failure or a pass. If a report is missing because
the model was blocked, the fixture's recorded result is not attributed to model quality.

## Limitations

- One run per fixture and condition. Model output is stochastic, so a single sample has high
  variance; results are evidence that the harness works and an indicative signal, not a
  statistically strong effect size.
- Fixtures are small and synthetic. Real repositories add context, flaky environments, and
  ambiguous requirements not represented here.
- Prompt-following and repair success depend on the model and client. A blocked/unavailable model
  is recorded as `blocked`, never as a pass.
- The report schema requirement is part of both prompts; a model that omits the JSON report is
  scored with `report_parsed: false` and zero detection rather than being silently repaired by the
  scorer.
- English-only fixtures and prompts.

## Current results

See [`evals/reports/SUMMARY.md`](../evals/reports/SUMMARY.md) and
[`evals/results/20270101-run/`](../evals/results/20270101-run/). The report states the exact model,
date, sample size, blocked runs, and aggregate metrics. Of 16 attempted cells, 13 were valid and 3
were blocked by provider quota; blocked cells are excluded from aggregates.
