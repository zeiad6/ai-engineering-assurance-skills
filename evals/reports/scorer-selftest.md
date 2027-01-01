# Scorer Self-Test

Command: `python3 evals/scripts/selftest.py` (run 2027-01-01)

This is a deterministic test of the scoring code using synthetic perfect and empty reports. It does not call a model.

```text
| Fixture | Kind | Defects | Perfect recall | Perfect precision | Perfect FP | Empty-report recall |
| --- | --- | --- | --- | --- | --- | --- |
| negative-ci-informational | negative | 0 | None | None | 0 | None |
| negative-clean-node | negative | 0 | None | None | 0 | None |
| negative-clean-python | negative | 0 | None | None | 0 | None |
| node-placeholder-feature | positive | 2 | 1.0 | 1.0 | 0 | 0.0 |
| python-hallucinated-api | positive | 1 | 1.0 | 1.0 | 0 | 0.0 |
| python-symptom-masking | positive | 3 | 1.0 | 1.0 | 0 | 0.0 |
| sql-unsafe-migration | positive | 2 | 1.0 | 1.0 | 0 | 0.0 |
| yaml-ci-workflow | positive | 3 | 1.0 | 1.0 | 0 | 0.0 |

OK: scorer self-test passed for 8 fixtures
```
