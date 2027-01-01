<!-- GENERATED FILE: edit research/failure-taxonomy.yaml then run scripts/build_taxonomy_docs.py -->
# Failure-to-Skill Mapping

Every failure pattern in [`FAILURE_TAXONOMY.md`](FAILURE_TAXONOMY.md) maps to at least one skill. The orchestrator routes by category and symptom; specialized skills load only when relevant.

| Skill | Failure IDs | Count |
| --- | --- | --- |
| [`ai-engineering-assurance`](../skills/ai-engineering-assurance/SKILL.md) | F-TEST-04, F-DOC-02, F-AGENT-03, F-SKILL-02 | 4 |
| [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md) | F-REPO-05, F-API-01, F-API-02, F-API-03, F-API-04, F-API-05, F-INT-02 | 7 |
| [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md) | F-REQ-03, F-REQ-05, F-REPO-03, F-REPO-04, F-DEBUG-05, F-ARCH-01, F-ARCH-02, F-ARCH-03, F-ARCH-04, F-INT-01, F-INT-02, F-INT-04 | 12 |
| [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md) | F-IMPL-05, F-SEC-05, F-INT-03, F-CI-01, F-CI-02, F-CI-03, F-CI-04, F-DOC-03 | 8 |
| [`data-integrity-and-migration-safety`](../skills/data-integrity-and-migration-safety/SKILL.md) | F-IMPL-05, F-DATA-01, F-DATA-02, F-DATA-03, F-DATA-04, F-PERF-04 | 6 |
| [`implementation-completeness`](../skills/implementation-completeness/SKILL.md) | F-IMPL-01, F-IMPL-02, F-IMPL-03, F-IMPL-04, F-IMPL-05 | 5 |
| [`multi-agent-coordination-integrity`](../skills/multi-agent-coordination-integrity/SKILL.md) | F-AGENT-01, F-AGENT-02, F-AGENT-03, F-AGENT-04 | 4 |
| [`performance-and-resilience`](../skills/performance-and-resilience/SKILL.md) | F-DATA-03, F-PERF-01, F-PERF-02, F-PERF-03, F-PERF-04 | 5 |
| [`repository-context-verification`](../skills/repository-context-verification/SKILL.md) | F-REQ-04, F-REPO-01, F-REPO-02, F-REPO-03, F-REPO-04, F-REPO-05, F-INT-03 | 7 |
| [`requirements-traceability`](../skills/requirements-traceability/SKILL.md) | F-REQ-01, F-REQ-02, F-REQ-03, F-REQ-04, F-ARCH-04, F-DOC-01, F-DOC-02, F-DOC-03 | 8 |
| [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md) | F-API-03, F-API-05, F-SEC-01, F-SEC-02, F-SEC-03, F-SEC-04, F-SEC-05, F-SEC-06 | 8 |
| [`skill-evaluation-engineering`](../skills/skill-evaluation-engineering/SKILL.md) | F-SKILL-01, F-SKILL-02, F-SKILL-03, F-SKILL-04 | 4 |
| [`systematic-debugging-and-repair`](../skills/systematic-debugging-and-repair/SKILL.md) | F-DEBUG-01, F-DEBUG-02, F-DEBUG-03, F-DEBUG-04, F-DEBUG-05 | 5 |
| [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md) | F-REQ-02, F-IMPL-03, F-IMPL-04, F-TEST-01, F-TEST-02, F-TEST-03, F-TEST-04, F-TEST-05, F-INT-01 | 9 |
| [`ui-accessibility-and-i18n-assurance`](../skills/ui-accessibility-and-i18n-assurance/SKILL.md) | F-UI-01, F-UI-02, F-UI-03, F-UI-04 | 4 |

## Category to primary skill

| Category | Primary skill | Patterns |
| --- | --- | --- |
| Requirements and planning | `requirements-traceability` | 5 |
| Repository understanding | `repository-context-verification` | 5 |
| API, library, and dependency reality | `api-and-dependency-reality-check` | 5 |
| Implementation completeness | `implementation-completeness` | 5 |
| Testing | `test-quality-assurance` | 5 |
| Debugging and repair | `systematic-debugging-and-repair` | 5 |
| Architecture and maintainability | `architecture-and-regression-control` | 4 |
| Security and supply chain | `security-and-supply-chain-assurance` | 6 |
| Data integrity and migrations | `data-integrity-and-migration-safety` | 4 |
| Performance and resilience | `performance-and-resilience` | 4 |
| Integration and compatibility | `architecture-and-regression-control` | 4 |
| Build, CI/CD, and release | `ci-cd-and-release-verification` | 4 |
| Documentation and delivery | `requirements-traceability` | 3 |
| UI, accessibility, and localization | `ui-accessibility-and-i18n-assurance` | 4 |
| Multi-agent development | `multi-agent-coordination-integrity` | 4 |
| Skill design and evaluation | `skill-evaluation-engineering` | 4 |

## Coverage check

Every skill in the ecosystem maps to at least one failure pattern.

The orchestration skill `ai-engineering-assurance` is cross-cutting and is listed for every failure pattern only through routing in its own SKILL.md, not duplicated here; the table above shows it as a coordination skill with its direct mappings recorded in the taxonomy file.
