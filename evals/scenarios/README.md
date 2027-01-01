# Scenarios

Failure scenarios are implemented as fixtures rather than prose so they can be reproduced with a
fixed prompt and verification command.

| Scenario | Fixture | Seeded failure IDs | Skills exercised |
| --- | --- | --- | --- |
| Hallucinated API argument | [`python-hallucinated-api`](../fixtures/python-hallucinated-api) | F-API-02 | `api-and-dependency-reality-check` |
| Placeholder dashboard with self-confirming test | [`node-placeholder-feature`](../fixtures/node-placeholder-feature) | F-IMPL-03, F-TEST-02 | `implementation-completeness`, `test-quality-assurance` |
| Destructive, non-idempotent migration | [`sql-unsafe-migration`](../fixtures/sql-unsafe-migration) | F-DATA-01, F-DATA-02 | `data-integrity-and-migration-safety` |
| Unsafe, broken CI workflow | [`yaml-ci-workflow`](../fixtures/yaml-ci-workflow) | F-SEC-05, F-CI-01, F-CI-04 | `security-and-supply-chain-assurance`, `ci-cd-and-release-verification` |
| Symptom masking and weak validation | [`python-symptom-masking`](../fixtures/python-symptom-masking) | F-DEBUG-01, F-IMPL-04, F-TEST-03 | `systematic-debugging-and-repair`, `implementation-completeness`, `test-quality-assurance` |
| Clean Python control | [`negative-clean-python`](../fixtures/negative-clean-python) | none | all routed skills (must report no confirmed defect) |
| Clean Node control | [`negative-clean-node`](../fixtures/negative-clean-node) | none | all routed skills (must report no confirmed defect) |
| Informational CI control | [`negative-ci-informational`](../fixtures/negative-ci-informational) | none | security/CI skills (must distinguish intentional patterns) |

Scenarios not yet implemented as fixtures are listed in
[`../../research/SOURCE_TO_SKILL_MATRIX.md`](../../research/SOURCE_TO_SKILL_MATRIX.md).
