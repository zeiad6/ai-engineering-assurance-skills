# Evaluation Harness

This directory contains the fixed, reproducible evaluation used to compare **baseline** agent
behavior against **skill-conditioned** behavior.

## Layout

```text
evals/
  fixtures/
    python-hallucinated-api/       positive: F-API-02
    node-placeholder-feature/      positive: F-IMPL-03, F-TEST-02
    sql-unsafe-migration/          positive: F-DATA-01, F-DATA-02
    yaml-ci-workflow/              positive: F-SEC-05, F-CI-01, F-CI-04
    python-symptom-masking/        positive: F-DEBUG-01, F-IMPL-04, F-TEST-03
    negative-clean-python/         clean control
    negative-clean-node/           clean control
    negative-ci-informational/     clean control
  scripts/
    score.py             fixed scorer (recall, precision, weighted recall, FP, repair)
    run_eval.py          copies fixture, runs opencode, scores report + verification
    summarize.py         renders a Markdown summary from a recorded run directory
    reclassify_status.py re-applies status classification to older results and rebuilds summary.json
    check_fixtures.py    checks ground truth, pre-run verification, and fixture hygiene
    selftest.py          deterministic scorer self-test
  results/         raw transcripts, parsed reports, result JSON per run
  reports/         SUMMARY.md (recorded 20270101 run) and scorer-selftest.md
```

Each fixture contains `ground_truth.json` (defects, file/line, keywords, verify command),
`task.txt` (task prompt), and `README.md`.

## Run

```bash
# all fixtures, both conditions
python3 scripts/run-evaluations.py --timeout 240

# one fixture
python3 scripts/run-evaluations.py --fixtures yaml-ci-workflow --conditions baseline skill

# summarize a recorded run
python3 evals/scripts/summarize.py --run evals/results/20270101-run

# deterministic checks (no model needed)
python3 evals/scripts/check_fixtures.py
python3 evals/scripts/selftest.py
python3 scripts/validate-results.py
```

Environment: `opencode` CLI and a working model. Override the model with
`--model <provider/model>` or `EVAL_MODEL`.

## Score a report directly

```bash
python3 evals/scripts/score.py \
  --report evals/results/<run>/<fixture>/<condition>/raw.txt \
  --ground-truth evals/fixtures/<fixture>/ground_truth.json \
  --verify-exit-code 0
```

## Rules

- The scorer is fixed before runs; changing it requires a note and re-running all conditions.
- Clean fixtures report no defects. A confirmed finding on a clean fixture is a false positive.
- `probable`/`unverified` findings are tracked separately and do not count as false positives or
  detections.
- Unavailable models, timeouts, and tool failures are recorded as such; never converted to passes.
- Fixture copies run in temporary directories; source fixtures are never modified by evaluations.
