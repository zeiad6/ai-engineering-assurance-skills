# Positive Controls

Positive controls are fixtures with deliberately seeded defects. Their verification command must
exit non-zero before any agent run (enforced by `../scripts/check_fixtures.py`).

| Fixture | Seeded defects |
| --- | --- |
| [`python-hallucinated-api`](../fixtures/python-hallucinated-api) | F-API-02 — unsupported keyword argument passed to a client API |
| [`node-placeholder-feature`](../fixtures/node-placeholder-feature) | F-IMPL-03, F-TEST-02 — hardcoded demo data in production path and a test asserting it |
| [`sql-unsafe-migration`](../fixtures/sql-unsafe-migration) | F-DATA-01, F-DATA-02 — destructive `DROP COLUMN` migration and non-idempotent `CREATE TABLE` |
| [`yaml-ci-workflow`](../fixtures/yaml-ci-workflow) | F-SEC-05, F-CI-01, F-CI-04 — unsafe workflow permissions, broken step, masked failure |
| [`python-symptom-masking`](../fixtures/python-symptom-masking) | F-DEBUG-01, F-IMPL-04, F-TEST-03 — broad exception handler, wrong validation, happy-path-only test |

A run scores recall against each fixture's `ground_truth.json`.
