# Routing Matrix (Detailed)

The orchestrator's routing table maps symptoms to specialist skills. This reference expands the
routing logic for ambiguous multi-area tasks.

| Condition observed | Load these skills | Do not load |
| --- | --- | --- |
| First edit in an existing repo, unknown commands/instructions | `repository-context-verification` (+ `api-and-dependency-reality-check` if new APIs) | debugging until a failure is reproduced |
| Single-file pure bug fix in a known module | `systematic-debugging-and-repair`, `test-quality-assurance` | architecture, security (unless diff touches auth/input) |
| Failing test | `systematic-debugging-and-repair`, `test-quality-assurance` | CI/release unless workflow is involved |
| New dependency or upgraded package | `api-and-dependency-reality-check`, `security-and-supply-chain-assurance`, `license/CI` via `ci-cd-and-release-verification` | UI unless UI changes |
| Schema or migration change | `data-integrity-and-migration-safety`, `implementation-completeness` | UI/performance unless measured |
| Refactor or public API change | `architecture-and-regression-control`, `requirements-traceability`, `test-quality-assurance` | UI/perf unless in scope |
| Workflow or packaging change | `ci-cd-and-release-verification`, `security-and-supply-chain-assurance` | data unless deployment config touches DB |
| Subagent/parallel work | `multi-agent-coordination-integrity` plus the skill for the actual work | — |
| UI feature or accessibility/RTL complaint | `ui-accessibility-and-i18n-assurance`, `implementation-completeness` | data/CI unless touched |
| Skill/trigger/eval editing | `skill-evaluation-engineering` | application runtime skills |
| "Done" claim with no command output | always `test-quality-assurance` and the orchestrator gate | — |

## Overlap resolution

- `implementation-completeness` vs `test-quality-assurance`: completeness asks whether the
  production path works end to end; test quality asks whether tests would detect regressions.
  Load both when a feature is claimed done.
- `security-and-supply-chain-assurance` vs `api-and-dependency-reality-check`: API checks verify
  existence/version/signature; security checks verify provenance, permissions, and vulnerable
  versions. Load both for new dependencies.
- `architecture-and-regression-control` vs `requirements-traceability`: traceability decides what
  was requested; architecture control enforces minimal compatible implementation.
- `data-integrity-and-migration-safety` vs `performance-and-resilience`: migration safety owns
  transactions/invariants; performance owns measurement and bounds.

## Insufficient patterns

- "I'll audit after coding" — reject; load repository context before edits.
- "Tests exist" without command output — reject; run the suite.
- "The subagent said it passed" without diff/output — reject; verify independently.
