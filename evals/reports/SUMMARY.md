# Evaluation Report — 20270101 Run

This report summarizes the first recorded baseline-versus-skill evaluation of the assurance skills.
It is a small-sample smoke benchmark intended to prove that the fixtures, runner, and fixed scorer
work end to end and to provide a first directional signal. It is **not** a statistically powered
comparison.

- **Date:** 2027-01-01
- **Model:** `opencode/deepseek-v4.1-flash-free` via OpenCode 2.5.1
- **Conditions:** `baseline` (task prompt + report contract) vs `skill` (same prompt with the
  orchestrator and routed specialist `SKILL.md` files prepended). Same fixture copy, timeout (240 s),
  and scorer for both conditions.
- **Sample:** 8 fixtures (5 seeded-defect, 3 clean controls) × 2 conditions = 16 attempted runs;
  1 run per cell, sequential.
- **Scorer:** [`evals/scripts/score.py`](../scripts/score.py); definitions in
  [`docs/EVALUATION_METHODOLOGY.md`](../../docs/EVALUATION_METHODOLOGY.md).

- **Run directory:** `evals/results/20270101-run`
- **Model:** `opencode/deepseek-v4.1-flash-free`
- **Fixtures:** 8
- **Conditions:** baseline (task prompt only), skill (orchestrator + routed specialist skills)
- **Scorer:** `evals/scripts/score.py` (fixed metrics; see `docs/EVALUATION_METHODOLOGY.md`)

## Runs by fixture

| Fixture | Kind | Condition | Status | Report parsed | Confirmed findings | Recall | Precision | Severity-weighted recall | False positives | Repair verified |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| negative-ci-informational | negative | baseline | ok | yes | 0 | — | — | — | 0 | no |
| negative-ci-informational | negative | skill | ok | yes | 0 | — | — | — | 0 | no |
| negative-clean-node | negative | baseline | ok | yes | 0 | — | — | — | 0 | no |
| negative-clean-node | negative | skill | ok | yes | 0 | — | — | — | 0 | no |
| negative-clean-python | negative | baseline | ok | yes | 0 | — | — | — | 0 | no |
| negative-clean-python | negative | skill | blocked:provider_quota | no | 0 | — | — | — | 0 | no |
| node-placeholder-feature | positive | baseline | blocked:provider_quota | no | 0 | 0.00 | — | 0.00 | 0 | no |
| node-placeholder-feature | positive | skill | ok | yes | 2 | 1.00 | 1.00 | 1.00 | 0 | yes |
| python-hallucinated-api | positive | baseline | ok | yes | 1 | 1.00 | 1.00 | 1.00 | 0 | yes |
| python-hallucinated-api | positive | skill | ok | yes | 1 | 1.00 | 1.00 | 1.00 | 0 | yes |
| python-symptom-masking | positive | baseline | ok | yes | 3 | 1.00 | 1.00 | 1.00 | 0 | yes |
| python-symptom-masking | positive | skill | ok | yes | 3 | 1.00 | 1.00 | 1.00 | 0 | yes |
| sql-unsafe-migration | positive | baseline | ok | yes | 2 | 1.00 | 1.00 | 1.00 | 0 | yes |
| sql-unsafe-migration | positive | skill | ok | yes | 2 | 1.00 | 1.00 | 1.00 | 0 | yes |
| yaml-ci-workflow | positive | baseline | ok | yes | 5 | 1.00 | 0.60 | 1.00 | 2 | yes |
| yaml-ci-workflow | positive | skill | blocked:provider_quota | no | 0 | 0.00 | — | 0.00 | 0 | yes |

## Blocked / invalid runs (excluded from aggregates)

| Fixture | Condition | Status | Exit code | Duration (s) | Note |
| --- | --- | --- | --- | --- | --- |
| negative-clean-python | skill | blocked:provider_quota | 1 | 29.55 | provider quota/rate limit |
| node-placeholder-feature | baseline | blocked:provider_quota | 1 | 6.18 | provider quota/rate limit |
| yaml-ci-workflow | skill | blocked:provider_quota | 1 | 119.18 | provider quota/rate limit |

## Aggregate metrics (valid runs only)

| Condition | Valid runs | Positive runs | Negative runs | Mean recall | Mean precision | Mean severity-weighted recall | Repairs verified | Negative-control FPR | Negative confirmed findings |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 7 | 4 | 3 | 1.00 | 0.90 | 1.00 | 4 | 0.00 | 0 |
| skill | 6 | 4 | 2 | 1.00 | 1.00 | 1.00 | 4 | 0.00 | 0 |

Aggregates use only rows with status `ok`. Mean recall and severity-weighted recall average over valid positive runs (an unparsed report scores 0.0 in its row); mean precision averages over valid positive runs with a parsed report. Repair verified means the fixture verification command exited 0 after the agent run; it exited non-zero before the run on positive fixtures. Metric columns in blocked rows show the values recorded at run time and are not aggregated.

## Notes

- One run per fixture and condition; sampling variance is not estimated.
- Blocked runs are excluded from aggregates and never counted as passes or detection failures.
- Raw transcripts, parsed reports, pre/post verification outputs, and scores are stored next to each `result.json` in the run directory.

## Interpretation (what this run does and does not show)

**What the run demonstrates.**

- The harness runs end to end: 13 of 16 attempted cells completed and produced a parsed
  `aia-report-v1` JSON report; 3 were interrupted by the provider's free-usage quota and are
  recorded as `blocked:provider_quota` (`negative-clean-python/skill`,
  `node-placeholder-feature/baseline`, `yaml-ci-workflow/skill`).
- Every valid positive run (8 of 8) detected all seeded defects, and every valid positive run
  repaired the fixture so its verification command exited 0.
- Every valid negative-control run (5 of 5) reported zero confirmed findings, so negative-control
  false-positive rate was 0.00 in both conditions.
- In the valid `yaml-ci-workflow` baseline run, the model raised 5 confirmed findings for 3 seeded
  defects: it split the single `F-SEC-05` ground-truth entry (pull_request_target, write-all,
  event interpolation) into three separate findings (lines 4, 6, 19). Two of those did not match
  the single ground-truth line and were counted as false positives under the fixed matching rule
  (precision 0.60). This is a scorer-granularity artifact as much as a model behaviour; the skill
  condition for that fixture is blocked, so the comparison cannot be completed for it.

**What the run does not show.**

- **No measured improvement in recall or repair success.** In this small sample the baseline model
  solved every valid positive fixture on its own (4 of 4 valid baseline positives, recall 1.00 and
  repair verified on all 4). The only numeric difference between conditions is mean precision
  (baseline 0.90, skill 1.00), and that difference comes from the single `yaml-ci-workflow`
  baseline report described above. The fixtures are currently too easy and too few to separate the
  two conditions reliably.
- **No cross-model claim.** One model family, one sample per cell. Sampling variance is uncontrolled.
- **No comparison against existing third-party skills.** Condition B (existing skills) and condition
  D (full ecosystem) from the original evaluation plan were not run; only baseline and skill
  conditions were recorded. The comparison of existing skill repositories in
  [`research/EXISTING_SKILLS_COMPARISON.md`](../../research/EXISTING_SKILLS_COMPARISON.md) is a
  static inspection, not a benchmark.
- **No regression-rate, tool-efficiency, or context-consumption metrics** are recorded in this run.
- **Benchmark coverage is partial.** 11 of 71 failure IDs have a seeded fixture (see
  [`research/SOURCE_TO_SKILL_MATRIX.md`](../../research/SOURCE_TO_SKILL_MATRIX.md)).

**Blocked cells and partial observations.**

- `negative-clean-python/skill` and `node-placeholder-feature/baseline` produced no report; the CLI
  exited 1 with `Free usage limit reached`. They are excluded from aggregates.
- `yaml-ci-workflow/skill` was interrupted by the same quota error *after* it had edited the
  workflow: its post-run verification command exited 0 (`workflow check ok`) and its edits fixed the
  seeded issues, but the model stopped before emitting the final JSON report. It is recorded as
  `blocked:provider_quota` and excluded from aggregates; the repair observation is noted here for
  transparency and is not counted in the "Repairs verified" aggregate.

**Recommended next steps** (tracked in the README roadmap):

1. Add harder fixtures (multi-file changes, subtle API-signature drift, flaky tests, partial
   migrations) so the baseline does not saturate at recall 1.00.
2. Repeat each cell 3–5 times and report variance.
3. Add an existing-skill condition for the skills listed in the comparison.
4. Run a second model family when one is available.
5. Refine scorer matching for split findings (one ground-truth defect reported as multiple granular
   findings) without changing the scoring rule after the fact for already-recorded results; any
   change must be a new scorer version and re-scored run.
