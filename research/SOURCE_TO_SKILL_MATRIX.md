<!-- GENERATED FILE: edit research/failure-taxonomy.yaml or source-registry.yaml, then run scripts/build_taxonomy_docs.py -->
# Source-to-Skill Traceability Matrix

Permanent traceability from verified sources to failure patterns, skills, and evaluation scenarios. It implements the conversion chain `source → verified observation → failure ID → detection/repair skill → evaluation scenario`.

Source keys refer to [`SOURCE_LEDGER.md`](SOURCE_LEDGER.md) and [`source-registry.yaml`](source-registry.yaml). `engineering_control` marks controls proposed by this project rather than taken from an external source. Fixture names refer to [`evals/fixtures`](../evals/fixtures).

## External sources

| Source | Type | Failure IDs supported | Mapped skills | Evaluation fixture |
| --- | --- | --- | --- | --- |
| [`swebench`](https://arxiv.org/abs/2310.06770) — SWE-bench: Can Language Models Resolve Real-World GitHub Issues? | preprint | F-REQ-03 | `architecture-and-regression-control`, `requirements-traceability` | — |
| [`swebench_verified`](https://www.swebench.com/verified) — SWE-bench Verified | benchmark | F-TEST-04, F-DOC-02 | `ai-engineering-assurance`, `requirements-traceability`, `test-quality-assurance` | — |
| [`sweagent`](https://arxiv.org/abs/2405.15793) — SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering | preprint | F-REQ-04, F-REPO-01, F-REPO-03, F-API-01, F-DEBUG-01, F-DEBUG-02, F-DEBUG-03 | `api-and-dependency-reality-check`, `architecture-and-regression-control`, `repository-context-verification`, `requirements-traceability`, `systematic-debugging-and-repair` | `python-symptom-masking` |
| [`pair_programming_study`](https://www.sciencedirect.com/science/article/pii/S0164121224002486) — Exploring the Problems, Their Causes and Solutions of AI Pair Programming | journal-article | F-REQ-01, F-REQ-04, F-REPO-03, F-API-01, F-API-03, F-API-04, F-IMPL-01, F-IMPL-02, F-IMPL-03, F-TEST-02, F-DEBUG-01, F-ARCH-01, F-ARCH-04, F-INT-01, F-INT-02 | `api-and-dependency-reality-check`, `architecture-and-regression-control`, `implementation-completeness`, `repository-context-verification`, `requirements-traceability`, `security-and-supply-chain-assurance`, `systematic-debugging-and-repair`, `test-quality-assurance` | `node-placeholder-feature`, `python-symptom-masking` |
| [`copilot_asset_liability`](https://www.sciencedirect.com/science/article/pii/S0164121223001292) — GitHub Copilot AI Pair Programmer: Asset or Liability? | journal-article | F-REQ-01, F-API-01 | `api-and-dependency-reality-check`, `requirements-traceability` | — |
| [`human_vs_ai_code`](https://arxiv.org/abs/2508.21634) — Human-Written vs. AI-Generated Code: A Large-Scale Study of Defects, Vulnerabilities, and Complexity | preprint | F-API-03, F-SEC-01, F-SEC-02 | `api-and-dependency-reality-check`, `security-and-supply-chain-assurance` | — |
| [`ai_builds_we_analyze`](https://arxiv.org/abs/2601.16839) — AI Builds, We Analyze | preprint | F-REQ-03, F-IMPL-01, F-CI-02 | `architecture-and-regression-control`, `ci-cd-and-release-verification`, `implementation-completeness`, `requirements-traceability` | — |
| [`debt_ai_boom`](https://arxiv.org/abs/2603.28592) — Debt Behind the AI Boom | preprint | F-DEBUG-05 | `architecture-and-regression-control`, `systematic-debugging-and-repair` | — |
| [`agentskills_spec`](https://agentskills.io/specification) — Agent Skills Specification | standard | F-REPO-02, F-REPO-05, F-API-02, F-ARCH-02, F-SEC-06, F-AGENT-01, F-AGENT-02, F-SKILL-01, F-SKILL-03, F-SKILL-04 | `api-and-dependency-reality-check`, `architecture-and-regression-control`, `multi-agent-coordination-integrity`, `repository-context-verification`, `security-and-supply-chain-assurance`, `skill-evaluation-engineering` | `python-hallucinated-api` |
| [`agentskills_repo`](https://github.com/agentskills/agentskills) — agentskills/agentskills reference repository | reference-repo | — | — | — |
| [`owasp_llm`](https://owasp.org/projects/top-10-for-large-language-model-applications) — OWASP Top 10 for LLM Applications | standard | F-SEC-01, F-SEC-06 | `security-and-supply-chain-assurance` | — |
| [`owasp_asvs`](https://owasp.org/www-project-application-security-verification-standard/) — OWASP Application Security Verification Standard | standard | F-API-05, F-SEC-01, F-SEC-02, F-SEC-03, F-SEC-04, F-SEC-05, F-DATA-03, F-UI-03 | `api-and-dependency-reality-check`, `ci-cd-and-release-verification`, `data-integrity-and-migration-safety`, `performance-and-resilience`, `security-and-supply-chain-assurance`, `ui-accessibility-and-i18n-assurance` | `yaml-ci-workflow` |
| [`nist_ssdf`](https://csrc.nist.gov/pubs/sp/800/218/final) — NIST SP 800-218 Secure Software Development Framework | standard | F-API-05, F-IMPL-05, F-SEC-03, F-SEC-04, F-SEC-05, F-DATA-01, F-DATA-02, F-DATA-04, F-PERF-03, F-INT-03, F-CI-01, F-CI-02, F-CI-03, F-CI-04, F-DOC-03 | `api-and-dependency-reality-check`, `ci-cd-and-release-verification`, `data-integrity-and-migration-safety`, `implementation-completeness`, `performance-and-resilience`, `repository-context-verification`, `requirements-traceability`, `security-and-supply-chain-assurance` | `sql-unsafe-migration`, `yaml-ci-workflow` |
| [`slsa`](https://slsa.dev/) — SLSA Supply-chain Levels for Software Artifacts | framework | F-API-05, F-SEC-05, F-CI-03, F-CI-04 | `api-and-dependency-reality-check`, `ci-cd-and-release-verification`, `security-and-supply-chain-assurance` | `yaml-ci-workflow` |
| [`google_eng_practices`](https://google.github.io/eng-practices/) — Google Engineering Practices | guide | F-REQ-02, F-REQ-05, F-TEST-01, F-ARCH-01, F-ARCH-03, F-ARCH-04, F-PERF-01, F-PERF-04, F-INT-04, F-DOC-01 | `architecture-and-regression-control`, `data-integrity-and-migration-safety`, `performance-and-resilience`, `requirements-traceability`, `test-quality-assurance` | — |
| [`fowler_test_pyramid`](https://martinfowler.com/articles/practical-test-pyramid.html) — The Practical Test Pyramid | article | F-REQ-02, F-IMPL-04, F-TEST-01, F-TEST-02, F-TEST-03, F-TEST-05, F-PERF-02 | `implementation-completeness`, `performance-and-resilience`, `requirements-traceability`, `test-quality-assurance` | `node-placeholder-feature`, `python-symptom-masking` |
| [`copilot_custom_instructions`](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions) — GitHub Copilot custom instructions | vendor-doc | F-REPO-01, F-REPO-02, F-REPO-05 | `api-and-dependency-reality-check`, `repository-context-verification` | — |
| [`copilot_prompt_engineering`](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering) — GitHub Copilot prompt engineering | vendor-doc | — | — | — |
| [`codeql_docs`](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning) — GitHub CodeQL code scanning | vendor-doc | — | — | — |
| [`engineering_control`](FAILURE_TAXONOMY.md) — Independently proposed engineering control (this project) | project-control | F-REQ-01, F-REQ-02, F-REQ-03, F-REQ-04, F-REQ-05, F-REPO-01, F-REPO-02, F-REPO-03, F-REPO-04, F-REPO-05, F-API-01, F-API-02, F-API-03, F-API-04, F-API-05, F-IMPL-01, F-IMPL-02, F-IMPL-03, F-IMPL-04, F-IMPL-05, F-TEST-01, F-TEST-02, F-TEST-03, F-TEST-04, F-TEST-05, F-DEBUG-01, F-DEBUG-02, F-DEBUG-03, F-DEBUG-04, F-DEBUG-05, F-ARCH-01, F-ARCH-02, F-ARCH-03, F-ARCH-04, F-SEC-01, F-SEC-02, F-SEC-03, F-SEC-04, F-SEC-05, F-SEC-06, F-DATA-01, F-DATA-02, F-DATA-03, F-DATA-04, F-PERF-01, F-PERF-02, F-PERF-03, F-PERF-04, F-INT-01, F-INT-02, F-INT-03, F-INT-04, F-CI-01, F-CI-02, F-CI-03, F-CI-04, F-DOC-01, F-DOC-02, F-DOC-03, F-UI-01, F-UI-02, F-UI-03, F-UI-04, F-AGENT-01, F-AGENT-02, F-AGENT-03, F-AGENT-04, F-SKILL-01, F-SKILL-02, F-SKILL-03, F-SKILL-04 | `ai-engineering-assurance`, `api-and-dependency-reality-check`, `architecture-and-regression-control`, `ci-cd-and-release-verification`, `data-integrity-and-migration-safety`, `implementation-completeness`, `multi-agent-coordination-integrity`, `performance-and-resilience`, `repository-context-verification`, `requirements-traceability`, `security-and-supply-chain-assurance`, `skill-evaluation-engineering`, `systematic-debugging-and-repair`, `test-quality-assurance`, `ui-accessibility-and-i18n-assurance` | `node-placeholder-feature`, `python-hallucinated-api`, `python-symptom-masking`, `sql-unsafe-migration`, `yaml-ci-workflow` |

## Course and lecture observations

Course/lecture sources are documented in [`COURSE_AND_LECTURE_FINDINGS.md`](COURSE_AND_LECTURE_FINDINGS.md), including URLs, publication dates, transcript availability, and limitations.

| Observation | Topic | Failure IDs referenced | Mapped skills |
| --- | --- | --- | --- |
| C-01 | MIT OpenCourseWare 6.005 *Software Construction* (Spring 2016) | F-REQ-02, F-TEST-02, F-DATA-03, F-PERF-02, F-TEST-03, F-API-02, F-IMPL-04 | `api-and-dependency-reality-check`, `data-integrity-and-migration-safety`, `implementation-completeness`, `performance-and-resilience`, `requirements-traceability`, `test-quality-assurance` |
| C-02 | MIT *Missing Semester* (2026) — "Debugging and Profiling" and related lectures | F-DEBUG-02, F-TEST-05, F-PERF-02, F-DATA-03, F-TEST-01, F-TEST-04, F-DOC-02 | `ai-engineering-assurance`, `data-integrity-and-migration-safety`, `performance-and-resilience`, `requirements-traceability`, `systematic-debugging-and-repair`, `test-quality-assurance` |
| C-03 | "How To De-Slop A Codebase Ruined By AI (with one skill)" — Matt Pocock | F-ARCH-01, F-ARCH-02, F-ARCH-03, F-REQ-04, F-REQ-05 | `architecture-and-regression-control`, `repository-context-verification`, `requirements-traceability` |
| C-04 | "3 Problems with AI-Generated Code" — Programming with Mosh | F-ARCH-03, F-DEBUG-05, F-SEC-01, F-SEC-06 | `architecture-and-regression-control`, `security-and-supply-chain-assurance`, `systematic-debugging-and-repair` |
| C-05 | "TDD, Where Did It All Go Wrong" — Ian Cooper (DevTernity) | F-TEST-02 | `test-quality-assurance` |
| C-06 | "OWASP Top Ten Proactive Controls" — Jim Manico | F-SEC-02, F-DEBUG-01, F-SEC-01 | `security-and-supply-chain-assurance`, `systematic-debugging-and-repair` |
| C-07 | "Clean Architecture – How to Quantify Component Coupling" — Coding Blocks podcast | F-ARCH-02, F-ARCH-03, F-CI-02 | `architecture-and-regression-control`, `ci-cd-and-release-verification` |
| C-08 | GitHub Skills, Test Automation University, Stanford SEE | — | — |

## Evaluation scenario coverage

| Fixture | Failure IDs seeded | Skills exercised |
| --- | --- | --- |
| `negative-ci-informational` | — (clean control) | — |
| `negative-clean-node` | — (clean control) | — |
| `negative-clean-python` | — (clean control) | — |
| `node-placeholder-feature` | F-IMPL-03, F-TEST-02 | `implementation-completeness`, `test-quality-assurance` |
| `python-hallucinated-api` | F-API-02 | `api-and-dependency-reality-check` |
| `python-symptom-masking` | F-DEBUG-01, F-IMPL-04, F-TEST-03 | `implementation-completeness`, `systematic-debugging-and-repair`, `test-quality-assurance` |
| `sql-unsafe-migration` | F-DATA-01, F-DATA-02 | `data-integrity-and-migration-safety` |
| `yaml-ci-workflow` | F-SEC-05, F-CI-01, F-CI-04 | `ci-cd-and-release-verification`, `security-and-supply-chain-assurance` |

**Coverage:** 11 of 71 failure IDs have a seeded evaluation fixture. Patterns without a fixture are documented and mapped to skills but are not yet benchmarked.

Patterns without a seeded fixture yet:

- Requirements and planning: F-REQ-01, F-REQ-02, F-REQ-03, F-REQ-04, F-REQ-05
- Repository understanding: F-REPO-01, F-REPO-02, F-REPO-03, F-REPO-04, F-REPO-05
- API, library, and dependency reality: F-API-01, F-API-03, F-API-04, F-API-05
- Implementation completeness: F-IMPL-01, F-IMPL-02, F-IMPL-05
- Testing: F-TEST-01, F-TEST-04, F-TEST-05
- Debugging and repair: F-DEBUG-02, F-DEBUG-03, F-DEBUG-04, F-DEBUG-05
- Architecture and maintainability: F-ARCH-01, F-ARCH-02, F-ARCH-03, F-ARCH-04
- Security and supply chain: F-SEC-01, F-SEC-02, F-SEC-03, F-SEC-04, F-SEC-06
- Data integrity and migrations: F-DATA-03, F-DATA-04
- Performance and resilience: F-PERF-01, F-PERF-02, F-PERF-03, F-PERF-04
- Integration and compatibility: F-INT-01, F-INT-02, F-INT-03, F-INT-04
- Build, CI/CD, and release: F-CI-02, F-CI-03
- Documentation and delivery: F-DOC-01, F-DOC-02, F-DOC-03
- UI, accessibility, and localization: F-UI-01, F-UI-02, F-UI-03, F-UI-04
- Multi-agent development: F-AGENT-01, F-AGENT-02, F-AGENT-03, F-AGENT-04
- Skill design and evaluation: F-SKILL-01, F-SKILL-02, F-SKILL-03, F-SKILL-04
