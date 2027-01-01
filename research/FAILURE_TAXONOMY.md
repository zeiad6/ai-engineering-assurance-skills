<!-- GENERATED FILE: edit research/failure-taxonomy.yaml then run scripts/build_taxonomy_docs.py -->
# Failure Taxonomy

This is the canonical failure database for AI Engineering Assurance Skills. It contains **71 failure patterns** across **16 categories**. Each pattern has a stable ID (used by evaluation scenarios and findings reports), a root cause, evidence sources, detection signals, repair guidance, verification, false-positive controls, approval conditions, and linked skills.

The machine-readable source of truth is [`failure-taxonomy.yaml`](failure-taxonomy.yaml). Source keys map to entries in [`SOURCE_LEDGER.md`](SOURCE_LEDGER.md) through [`source-registry.yaml`](source-registry.yaml). `engineering_control` marks controls proposed independently by this project rather than taken from a source.

**Reading the evidence column.** Verified external sources support the failure class or control direction; they do not prove that every model exhibits every pattern at the stated frequency. Frequency is qualitative and never invented. Preprints are marked as such in the source ledger. Confidence reflects the strength of evidence plus field experience, not a statistical estimate.

## Summary

| Category | Prefix | Patterns | Primary skill |
| --- | --- | --- | --- |
| Requirements and planning | F-REQ | 5 | `requirements-traceability` |
| Repository understanding | F-REPO | 5 | `repository-context-verification` |
| API, library, and dependency reality | F-API | 5 | `api-and-dependency-reality-check` |
| Implementation completeness | F-IMPL | 5 | `implementation-completeness` |
| Testing | F-TEST | 5 | `test-quality-assurance` |
| Debugging and repair | F-DEBUG | 5 | `systematic-debugging-and-repair` |
| Architecture and maintainability | F-ARCH | 4 | `architecture-and-regression-control` |
| Security and supply chain | F-SEC | 6 | `security-and-supply-chain-assurance` |
| Data integrity and migrations | F-DATA | 4 | `data-integrity-and-migration-safety` |
| Performance and resilience | F-PERF | 4 | `performance-and-resilience` |
| Integration and compatibility | F-INT | 4 | `architecture-and-regression-control` |
| Build, CI/CD, and release | F-CI | 4 | `ci-cd-and-release-verification` |
| Documentation and delivery | F-DOC | 3 | `requirements-traceability` |
| UI, accessibility, and localization | F-UI | 4 | `ui-accessibility-and-i18n-assurance` |
| Multi-agent development | F-AGENT | 4 | `multi-agent-coordination-integrity` |
| Skill design and evaluation | F-SKILL | 4 | `skill-evaluation-engineering` |

Severity scale: **Critical** (data loss, security compromise, or false completion claims), **High** (broken functionality, hidden regressions, major security/reliability risk), **Medium** (maintainability, bounded inefficiency, degraded UX), **Low** (cosmetic or advisory). Likelihood is a qualitative triage aid, not a measured probability.

## Requirements and planning (`F-REQ`)

Primary skill: [`requirements-traceability`](../skills/requirements-traceability/SKILL.md). Patterns: 5.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-REQ-01](#f-req-01) | Misinterpreted requirement | High | High | High |
| [F-REQ-02](#f-req-02) | Missing acceptance criteria | High | High | High |
| [F-REQ-03](#f-req-03) | Unnoticed requirement dependency | High | Medium | High |
| [F-REQ-04](#f-req-04) | Unsupported assumption about expected behaviour | Medium | High | High |
| [F-REQ-05](#f-req-05) | Scope expansion without approval | Medium | High | High |

### F-REQ-01

**Misinterpreted requirement** — The implementation solves a different problem than the one requested, often because the agent paraphrased the request once and never re-read it.

- **Category:** `requirements-planning` (Requirements and planning)
- **Root cause:** Requirements were inferred from a summary or from similar past tasks instead of the literal request and its linked issue or spec.
- **Evidence sources:** `pair_programming_study`, `copilot_asset_liability`, `engineering_control`
- **Frequency evidence:** Reported repeatedly in pair-programming and Copilot studies; not quantified here.
- **Severity / likelihood / confidence:** High / High / High
- **Applicable project types:** All project types
- **Detection signals:** Restate the request verbatim and compare it with the implemented behaviour and changed files.; Check whether the agent's summary adds, drops, or renames a requirement.
- **Required inspection:** Re-read the original request, issue, or spec; quote the acceptance lines.; git diff --stat and map every changed file to a stated requirement.
- **Verification procedure:** Each stated requirement maps to code and to a test or explicit manual evidence; nothing extra is claimed as requested.
- **Recommended repair:** Rewrite the requirement list verbatim, mark mismatches, revert unrelated work, and implement the missing or wrong part.
- **Regression prevention:** Write measurable acceptance criteria before editing; keep a requirement-to-check matrix in the working notes.
- **False-positive risks:** User wording may be ambiguous and the agent's interpretation valid; ask once instead of guessing.
- **Human approval:** Not required for analysis; required before reverting user changes.
- **Related skills:** [`requirements-traceability`](../skills/requirements-traceability/SKILL.md)

### F-REQ-02

**Missing acceptance criteria** — Work proceeds without a testable definition of done, so "done" becomes whatever the agent implemented.

- **Category:** `requirements-planning` (Requirements and planning)
- **Root cause:** The task is treated as a coding prompt rather than a contract with observable outcomes.
- **Evidence sources:** `google_eng_practices`, `fowler_test_pyramid`, `engineering_control`
- **Frequency evidence:** Structurally common; source guidance is normative, not statistical.
- **Severity / likelihood / confidence:** High / High / High
- **Applicable project types:** All project types
- **Detection signals:** No stated expected behaviour, inputs, outputs, or error cases.; Completion claims cite only "implemented" rather than observed behaviour.
- **Required inspection:** List each requirement and ask: what command or observation proves it?
- **Verification procedure:** Every acceptance criterion has a verification method (test, command, or measured check) that was executed.
- **Recommended repair:** Turn vague goals into observable criteria with the user or from the issue; verify against them.
- **Regression prevention:** Use a requirement record with Source, Criterion, Verification, and Status columns.
- **False-positive risks:** Exploratory spikes intentionally have no acceptance criteria; label them as spikes.
- **Human approval:** False
- **Related skills:** [`requirements-traceability`](../skills/requirements-traceability/SKILL.md), [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md)

### F-REQ-03

**Unnoticed requirement dependency** — A requirement depends on another subsystem (auth, migration, config, API contract) that is not updated, so the change is incomplete in production.

- **Category:** `requirements-planning` (Requirements and planning)
- **Root cause:** Requirements were treated as independent checklist items without dependency mapping.
- **Evidence sources:** `swebench`, `ai_builds_we_analyze`, `engineering_control`
- **Frequency evidence:** Observed in repository-level benchmarks and build-system analyses; frequency not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Multi-component, full-stack, and data-backed projects
- **Detection signals:** A changed interface has callers, schemas, or config that are unchanged.; Tests exist only for the changed unit, not the cross-component path.
- **Required inspection:** Search references for every changed public symbol (rg, IDE find-usages, git grep).
- **Verification procedure:** Every dependent call site, schema, config key, and consumer is updated or explicitly proven unaffected.
- **Recommended repair:** Update dependents, add an integration test across the boundary, or narrow the feature and report the dependency as unresolved.
- **Regression prevention:** Before editing, list upstream and downstream consumers of each interface to be changed.
- **False-positive risks:** Dynamic dispatch or external consumers may not be visible in-repo; state the search scope.
- **Human approval:** False
- **Related skills:** [`requirements-traceability`](../skills/requirements-traceability/SKILL.md), [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

### F-REQ-04

**Unsupported assumption about expected behaviour** — The agent assumes formats, defaults, ordering, limits, or permissions that neither the code nor the request states.

- **Category:** `requirements-planning` (Requirements and planning)
- **Root cause:** Missing information was filled from training priors and never surfaced as a question or assumption.
- **Evidence sources:** `sweagent`, `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Common in agent logs; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / High
- **Applicable project types:** All project types
- **Detection signals:** Requirements contain "should", "probably", "typically", or unstated defaults.; Code contains magic constants with no source.
- **Required inspection:** List every assumption next to the source that would confirm or refute it.
- **Verification procedure:** Each assumption is either confirmed by code/docs/tests or listed as an open assumption with impact.
- **Recommended repair:** Confirm from the repo, tests, or user; adjust code; if unconfirmable, isolate behind a documented constant.
- **Regression prevention:** In the execution report, separate Observed facts from Assumptions and Unknowns.
- **False-positive risks:** Documented project conventions may make an assumption valid; cite the convention.
- **Human approval:** False
- **Related skills:** [`requirements-traceability`](../skills/requirements-traceability/SKILL.md), [`repository-context-verification`](../skills/repository-context-verification/SKILL.md)

### F-REQ-05

**Scope expansion without approval** — The agent adds refactors, dependencies, renames, or features that were not requested, enlarging risk and review cost.

- **Category:** `requirements-planning` (Requirements and planning)
- **Root cause:** Opportunistic improvement or "while I am here" edits without change control.
- **Evidence sources:** `google_eng_practices`, `engineering_control`
- **Frequency evidence:** Frequently observed in agent diffs; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / High
- **Applicable project types:** All project types
- **Detection signals:** Diff touches files unrelated to the stated requirement.; New dependencies, public API renames, or formatting-only churn appear.
- **Required inspection:** git diff --stat; for each file, record the requirement it serves or revert it.
- **Verification procedure:** Every changed file maps to a stated requirement or a necessary verified fix; unrelated changes are split out or reverted.
- **Recommended repair:** Revert unrelated hunks; propose them separately to the user with rationale.
- **Regression prevention:** Record non-goals in the plan; enforce a minimal-diff review gate before completion.
- **False-positive risks:** Some changes are required for build/test health; justify and link them to the task.
- **Human approval:** Conditional — ask before reverting user-authored or already-existing uncommitted work.
- **Related skills:** [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

## Repository understanding (`F-REPO`)

Primary skill: [`repository-context-verification`](../skills/repository-context-verification/SKILL.md). Patterns: 5.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-REPO-01](#f-repo-01) | Coding before inspecting the repository | High | High | High |
| [F-REPO-02](#f-repo-02) | Ignored project instructions | High | Medium | High |
| [F-REPO-03](#f-repo-03) | Modified the wrong files or duplicate implementation | Medium | Medium | High |
| [F-REPO-04](#f-repo-04) | Uncommitted user changes overwritten or ignored | Critical | Medium | High |
| [F-REPO-05](#f-repo-05) | Build or runtime assumptions from stale environment | Medium | Medium | High |

### F-REPO-01

**Coding before inspecting the repository** — The agent edits based on guesses about the stack, file layout, or behaviour instead of reading the repository first.

- **Category:** `repository-context` (Repository understanding)
- **Root cause:** Prompt-first planning without a discovery phase and without reading the primary entry points.
- **Evidence sources:** `sweagent`, `copilot_custom_instructions`, `engineering_control`
- **Frequency evidence:** Common failure in autonomous coding sessions; not quantified here.
- **Severity / likelihood / confidence:** High / High / High
- **Applicable project types:** All project types
- **Detection signals:** Edits occur before any list/read of manifest, entry point, or existing tests.; Paths in commands do not exist in `git ls-files`.
- **Required inspection:** git ls-files; read manifests, README, agent instructions, and the primary entry points.
- **Verification procedure:** A context record exists with stack, commands, and key paths, each backed by observed output.
- **Recommended repair:** Stop editing, build the context record, re-evaluate existing edits against real code, and undo invalid ones.
- **Regression prevention:** Block the first edit until the context record is complete.
- **False-positive risks:** Tiny self-contained tasks may only need a subset; record why the subset is sufficient.
- **Human approval:** False
- **Related skills:** [`repository-context-verification`](../skills/repository-context-verification/SKILL.md)

### F-REPO-02

**Ignored project instructions** — AGENTS.md, CLAUDE.md, CONTRIBUTING, linter config, or repository conventions exist and were not followed.

- **Category:** `repository-context` (Repository understanding)
- **Root cause:** Files were not discovered or were treated as documentation rather than binding project rules.
- **Evidence sources:** `copilot_custom_instructions`, `agentskills_spec`, `engineering_control`
- **Frequency evidence:** Common where agent instruction files exist.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Repositories with agent instructions or contribution guides
- **Detection signals:** Instructions explicitly state commands, layouts, or forbidden actions that the work violates.
- **Required inspection:** Find and read AGENTS.md, CLAUDE.md, .github/copilot-instructions.md, CONTRIBUTING*, README*.
- **Verification procedure:** Each binding instruction is either followed or the deviation is explicitly justified in the report.
- **Recommended repair:** Rework the change to follow instructions; include required checks and documentation.
- **Regression prevention:** Read instruction files first and turn binding rules into a checklist.
- **False-positive risks:** Conflicting instruction files; record precedence and ask when truly contradictory.
- **Human approval:** False
- **Related skills:** [`repository-context-verification`](../skills/repository-context-verification/SKILL.md)

### F-REPO-03

**Modified the wrong files or duplicate implementation** — A second implementation is added beside an existing one, or a non-authoritative copy/import path is edited.

- **Category:** `repository-context` (Repository understanding)
- **Root cause:** The search was too narrow (no callers, no generated directories, no monorepo map) or existing implementation was not located.
- **Evidence sources:** `sweagent`, `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Common in large repositories and generated trees; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / High
- **Applicable project types:** Monorepos, generated code, vendored dependencies
- **Detection signals:** A new symbol duplicates an existing symbol with similar name or behaviour.; Edits land in generated, vendored, or build-output directories.
- **Required inspection:** rg for the symbol/function concept; check callers; read generated-file headers and package boundaries.
- **Verification procedure:** Exactly one authoritative location is changed; generated files are regenerated from source.
- **Recommended repair:** Move the change to the authoritative source/implementation; delete the duplicate; regenerate if needed.
- **Regression prevention:** Map module ownership and search callers before adding new symbols.
- **False-positive risks:** Intentional parallel implementations (platform variants, major versions); confirm from docs or tests.
- **Human approval:** Conditional — removing duplicated implementations requires review.
- **Related skills:** [`repository-context-verification`](../skills/repository-context-verification/SKILL.md), [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

### F-REPO-04

**Uncommitted user changes overwritten or ignored** — The working tree contained user edits that the agent discarded, mixed into its change, or based decisions against without accounting for.

- **Category:** `repository-context` (Repository understanding)
- **Root cause:** `git status`/`git diff` was not inspected before editing, and files were overwritten wholesale.
- **Evidence sources:** `engineering_control`
- **Frequency evidence:** Iatrogenic risk of agentic editing; not quantified here.
- **Severity / likelihood / confidence:** Critical / Medium / High
- **Applicable project types:** Any dirty working tree
- **Detection signals:** Overwritten or reverted hunks that predate the agent's work.; A commit containing unrelated uncommitted changes.
- **Required inspection:** git status --short; git diff before touching files; snapshot pre-existing diff hashes.
- **Verification procedure:** Pre-existing changes are preserved byte-for-byte unless the user approved modifying them; the agent's diff is separable.
- **Recommended repair:** Restore overwritten work from the pre-edit diff or backups; ask the user before any destructive resolution.
- **Regression prevention:** Read the initial diff and record it; prefer additive edits; never reset/clean without explicit instruction.
- **False-positive risks:** User may have authorized overwriting a file; keep the approval in the transcript.
- **Human approval:** Yes — restoring or discarding user changes needs explicit confirmation.
- **Related skills:** [`repository-context-verification`](../skills/repository-context-verification/SKILL.md), [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

### F-REPO-05

**Build or runtime assumptions from stale environment** — The agent uses remembered versions of tools, SDKs, or commands instead of the installed versions and project wrappers.

- **Category:** `repository-context` (Repository understanding)
- **Root cause:** Environment state was not observed (lockfile, tool versions, container, Nix/venv, wrappers).
- **Evidence sources:** `copilot_custom_instructions`, `agentskills_spec`, `engineering_control`
- **Frequency evidence:** Common in reproducible-build and multi-version repos.
- **Severity / likelihood / confidence:** Medium / Medium / High
- **Applicable project types:** Projects with pinned toolchains, containers, or multiple runtimes
- **Detection signals:** Commands fail with version or module errors that a wrapper would avoid.; Code uses syntax unsupported by the pinned runtime.
- **Required inspection:** Read manifests/lockfiles, .nvmrc/.python-version, tool wrappers (Makefile, justfile, tox, package.json scripts), and run version commands with the project toolchain.
- **Verification procedure:** All executed commands use the project-pinned toolchain; runtime version is recorded.
- **Recommended repair:** Run with the project's wrappers; adjust code/config to the pinned version; update lockfile only when requested.
- **Regression prevention:** Record tool versions and canonical commands in the context record before editing.
- **False-positive risks:** Global tools may be intentionally mixed; confirm from docs.
- **Human approval:** False
- **Related skills:** [`repository-context-verification`](../skills/repository-context-verification/SKILL.md), [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md)

## API, library, and dependency reality (`F-API`)

Primary skill: [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md). Patterns: 5.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-API-01](#f-api-01) | Hallucinated function, method, or option | High | High | High |
| [F-API-02](#f-api-02) | Wrong signature or argument semantics | Medium | High | High |
| [F-API-03](#f-api-03) | Invented or wrong package name | High | Medium | High |
| [F-API-04](#f-api-04) | Version incompatibility or deprecated API | Medium | Medium | High |
| [F-API-05](#f-api-05) | Unsafe or unpinned dependency addition | High | Medium | High |

### F-API-01

**Hallucinated function, method, or option** — Code calls a function, method, keyword, or config option that does not exist in the installed version.

- **Category:** `api-dependency` (API, library, and dependency reality)
- **Root cause:** API usage generated from memory or from a different major version without symbol verification.
- **Evidence sources:** `sweagent`, `pair_programming_study`, `copilot_asset_liability`, `engineering_control`
- **Frequency evidence:** Frequently reported; hallucinated packages and APIs are a recurring theme in studies.
- **Severity / likelihood / confidence:** High / High / High
- **Applicable project types:** All library-dependent code
- **Detection signals:** Import errors, AttributeError, TypeError at first execution or type-check.; Symbol absent from installed package source, stubs, or reference docs for the installed version.
- **Required inspection:** Inspect installed package metadata and exports (python -c 'import x; dir(x)', inspect.signature, .pyi stubs, node_modules types, compiler errors).; Search the package's official docs for the pinned version.
- **Verification procedure:** A probe (compile, type-check, import + minimal call) against the installed dependency succeeds.
- **Recommended repair:** Replace with the real API in the installed version or raise the dependency version deliberately with changelog review.
- **Regression prevention:** Verify every non-trivial API call against installed source or versioned docs before use.
- **False-positive risks:** Dynamic attributes, metaprogramming, re-exports, plugins registered at runtime; verify via runtime probe.
- **Human approval:** False
- **Related skills:** [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md)

### F-API-02

**Wrong signature or argument semantics** — A function exists but is called with the wrong arguments, option name, positional order, return type, or async contract.

- **Category:** `api-dependency` (API, library, and dependency reality)
- **Root cause:** Signature and return type were guessed; no read of the declaration or type definition.
- **Evidence sources:** `engineering_control`, `agentskills_spec`
- **Frequency evidence:** Observed routinely in type-check failures; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / High
- **Applicable project types:** Statically or dynamically typed libraries
- **Detection signals:** Type checker errors, runtime TypeError, or silent misuse (e.g., passing sync callback to async API).; Argument names disagree with the declaration.
- **Required inspection:** Read the declaration/type stub; use inspect.signature or hover/types; run the type checker.
- **Verification procedure:** Type check passes with project strictness and an executable probe exercises the call path.
- **Recommended repair:** Correct arguments/awaits/return handling to match the declaration.
- **Regression prevention:** Quote the declaration or type before writing the call.
- **False-positive risks:** Wrapper functions intentionally adapt signatures; follow the local wrapper contract.
- **Human approval:** False
- **Related skills:** [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md)

### F-API-03

**Invented or wrong package name** — An import or dependency names a package that does not exist, is misspelled, was renamed, or is a typosquat.

- **Category:** `api-dependency` (API, library, and dependency reality)
- **Root cause:** Package names generated from memory; no registry check, no lockfile check, no import test.
- **Evidence sources:** `human_vs_ai_code`, `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Package-hallucination studies report recurring rates; exact values must be read from primary source.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Projects adding dependencies
- **Detection signals:** Package absent from registry or lockfile; import fails after install.; Name is close to a well-known package (typosquat risk).
- **Required inspection:** Check registry metadata for the exact name, publisher, repository, and release history (npm view, pip index versions, cargo search, gh repo view).
- **Verification procedure:** Package resolves from the configured registry, its repository/publisher matches expectations, and it installs in an isolated environment.
- **Recommended repair:** Use the real package name/version or remove the dependency and implement locally.
- **Regression prevention:** Never add an unverified dependency; check the registry and provenance before install.
- **False-positive risks:** Private registries or internal packages are legitimate; verify against the configured index and internal docs.
- **Human approval:** Conditional — installing new third-party code executes build scripts; require user approval for unreviewed packages.
- **Related skills:** [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md), [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md)

### F-API-04

**Version incompatibility or deprecated API** — Code targets a different major version than the project pins, or uses an API deprecated/removed in the installed version.

- **Category:** `api-dependency` (API, library, and dependency reality)
- **Root cause:** Docs or examples came from a different version than the lockfile.
- **Evidence sources:** `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Common in projects with old lockfiles or fast-moving frameworks.
- **Severity / likelihood / confidence:** Medium / Medium / High
- **Applicable project types:** Projects with pinned dependencies or multiple packages
- **Detection signals:** Lockfile version differs from docs version; deprecation warnings in build/test output.; Changelog shows a breaking change relevant to the code.
- **Required inspection:** Compare manifest/lockfile versions with the API docs version; run build with warnings enabled.
- **Verification procedure:** Code runs and tests pass against the locked version; deprecations introduced by the change are zero.
- **Recommended repair:** Adapt to the pinned version, or upgrade the dependency with changelog/migration review and full test run.
- **Regression prevention:** Read the version-specific docs and changelog for the exact installed version.
- **False-positive risks:** Compat shims may intentionally target multiple versions; test the matrix or confirm supported range.
- **Human approval:** Conditional — dependency upgrades require approval when they change lockfiles or runtime requirements.
- **Related skills:** [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md)

### F-API-05

**Unsafe or unpinned dependency addition** — A dependency is added without a lockfile update, pinned range, license check, or consideration of install-time scripts and transitive risk.

- **Category:** `api-dependency` (API, library, and dependency reality)
- **Root cause:** Package added to make one line easier without supply-chain review.
- **Evidence sources:** `nist_ssdf`, `slsa`, `owasp_asvs`, `engineering_control`
- **Frequency evidence:** Recurring in agent-authored PRs; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Projects with dependency manifests
- **Detection signals:** Manifest changes without lockfile; wildcard/latest versions; unknown maintainer; postinstall scripts.
- **Required inspection:** Diff manifests and lockfiles; run osv-scanner/audit tooling if available; inspect package scripts and license.
- **Verification procedure:** Dependency is justified, pinned per project policy, license-compatible, scanner-clean or documented, and lockfile updated.
- **Recommended repair:** Remove unnecessary dependency or pin/verify it; prefer the standard library or existing dependency.
- **Regression prevention:** Require a necessity note for each new dependency and run the dependency audit in CI.
- **False-positive risks:** Intentional floating versions in libraries; policy may allow ranges. Check repo policy.
- **Human approval:** Conditional — new dependencies need user approval when policy is absent.
- **Related skills:** [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md), [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md)

## Implementation completeness (`F-IMPL`)

Primary skill: [`implementation-completeness`](../skills/implementation-completeness/SKILL.md). Patterns: 5.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-IMPL-01](#f-impl-01) | Placeholder or stub shipped as complete | High | Medium | High |
| [F-IMPL-02](#f-impl-02) | Unconnected UI or feature | High | Medium | High |
| [F-IMPL-03](#f-impl-03) | Mock, fixture, or sample data in production path | Critical | Medium | High |
| [F-IMPL-04](#f-impl-04) | Incomplete error and edge-case handling | Medium | High | High |
| [F-IMPL-05](#f-impl-05) | Missing migration, initialization, or configuration step | High | Medium | High |

### F-IMPL-01

**Placeholder or stub shipped as complete** — Functions return dummy values, `NotImplemented`, empty bodies, hardcoded fixtures, or TODO markers while the task is reported done.

- **Category:** `implementation-completeness` (Implementation completeness)
- **Root cause:** Completion was claimed from file scaffolding rather than behaviour.
- **Evidence sources:** `ai_builds_we_analyze`, `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Frequently observed in agent-generated drafts; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** All project types
- **Detection signals:** TODO/FIXME/XXX/pass/NotImplemented/placeholder/dummy/return [] in production paths.; Output is constant regardless of input.
- **Required inspection:** rg for placeholder markers, empty bodies, mock/fixture imports in non-test paths; execute the path end-to-end.
- **Verification procedure:** The real input produces a real output/state change; no placeholder markers remain on the changed path.
- **Recommended repair:** Implement the missing behaviour or explicitly downgrade status to incomplete with the remaining work listed.
- **Regression prevention:** Define completion as observed behaviour with real inputs; run a smoke path before claiming completion.
- **False-positive risks:** Intentional interface stubs for abstract methods or feature-flagged work; verify the branch is reachable and documented.
- **Human approval:** False
- **Related skills:** [`implementation-completeness`](../skills/implementation-completeness/SKILL.md)

### F-IMPL-02

**Unconnected UI or feature** — A component, route, handler, or service exists in isolation and is never wired to the application.

- **Category:** `implementation-completeness` (Implementation completeness)
- **Root cause:** Components were created individually without tracing the call path from entry point to effect.
- **Evidence sources:** `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Common in generated frontends; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Frontend, full-stack, and multi-module applications
- **Detection signals:** Component/route defined but not imported or registered; API client unused.; Works in a story/test but not when the app is run.
- **Required inspection:** Trace entry point → router/registration → handler → service → storage/response; search references for each new symbol.
- **Verification procedure:** The feature is exercised through the real application path (browser, HTTP request, CLI invocation), with evidence.
- **Recommended repair:** Wire the component into routing/navigation/providers and connect the real API/client; remove unused scaffolding.
- **Regression prevention:** Start from the wired end-to-end path (route → component → API), then fill in details.
- **False-positive risks:** Libraries export public components not wired internally by design; verify intended consumer.
- **Human approval:** False
- **Related skills:** [`implementation-completeness`](../skills/implementation-completeness/SKILL.md)

### F-IMPL-03

**Mock, fixture, or sample data in production path** — Production code returns seeded demo data or calls a mock service instead of the real integration.

- **Category:** `implementation-completeness` (Implementation completeness)
- **Root cause:** A demo was built first and never replaced; tests passed against the mock.
- **Evidence sources:** `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Observed in generated prototypes; not quantified here.
- **Severity / likelihood / confidence:** Critical / Medium / High
- **Applicable project types:** Applications with external services or persistence
- **Detection signals:** Inline arrays of sample data, mock imports in runtime modules, hardcoded IDs/tokens.; Network calls absent; data identical every run.
- **Required inspection:** Search for mock/fixture/sample/demo imports in non-test source; trace data source at runtime.
- **Verification procedure:** Production path hits the real configuration-driven service and behaviour changes with real input.
- **Recommended repair:** Replace mocks with real client calls and configuration; keep fakes only in tests behind explicit boundaries.
- **Regression prevention:** Separate fake adapters behind interfaces; add a startup/integration check that real integration is configured.
- **False-positive risks:** Demo apps, fixtures under `examples/`, and documented offline modes; verify context and labels.
- **Human approval:** Conditional — pointing a service at a live external system needs credentials and authorization.
- **Related skills:** [`implementation-completeness`](../skills/implementation-completeness/SKILL.md), [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md)

### F-IMPL-04

**Incomplete error and edge-case handling** — Only the happy path is implemented; invalid input, not-found, timeouts, empty states, and permission failures are unhandled or crash.

- **Category:** `implementation-completeness` (Implementation completeness)
- **Root cause:** Implementation followed the success scenario and tests covered only it.
- **Evidence sources:** `fowler_test_pyramid`, `engineering_control`
- **Frequency evidence:** Common; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / High
- **Applicable project types:** All project types
- **Detection signals:** Unchecked error returns, bare excepts, unvalidated input, missing 4xx/empty-state branches.
- **Required inspection:** Enumerate boundary inputs (empty, null, max, malformed, unauthorized, downstream failure) and run tests for each.
- **Verification procedure:** Each identified edge case has explicit behaviour and a passing test or documented decision.
- **Recommended repair:** Add validation, typed errors, and tests for the real failure modes; avoid swallowing errors.
- **Regression prevention:** Enumerate edge cases when writing acceptance criteria, not after implementation.
- **False-positive risks:** Validation may occur at a framework boundary; confirm the framework actually handles it.
- **Human approval:** False
- **Related skills:** [`implementation-completeness`](../skills/implementation-completeness/SKILL.md), [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md)

### F-IMPL-05

**Missing migration, initialization, or configuration step** — The code depends on a new table, env var, config key, or initialization step that no script or documentation provides.

- **Category:** `implementation-completeness` (Implementation completeness)
- **Root cause:** Only the feature code was written; operational prerequisites were not enumerated.
- **Evidence sources:** `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Common in full-stack changes; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Applications with persistence or configuration
- **Detection signals:** New env/config reads absent from examples, templates, deployment config, and docs.; Schema usage without migration.
- **Required inspection:** List new env/config/schema dependencies and search where they are provisioned and documented.
- **Verification procedure:** A clean-environment setup (fresh install/migration) starts the app and exercises the feature.
- **Recommended repair:** Add migration, config template/example, startup validation, and docs; test from a clean state.
- **Regression prevention:** Include provisioning steps in the definition of done.
- **False-positive risks:** Platform-injected env vars (e.g., managed hosting) may not appear in repo config; verify deployment docs.
- **Human approval:** Conditional — adding production config/secrets needs the owner.
- **Related skills:** [`implementation-completeness`](../skills/implementation-completeness/SKILL.md), [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md), [`data-integrity-and-migration-safety`](../skills/data-integrity-and-migration-safety/SKILL.md)

## Testing (`F-TEST`)

Primary skill: [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md). Patterns: 5.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-TEST-01](#f-test-01) | No tests for new or changed behaviour | High | High | High |
| [F-TEST-02](#f-test-02) | Tests assert implementation details or mocks instead of behaviour | High | Medium | High |
| [F-TEST-03](#f-test-03) | Missing edge, negative, and error-path tests | Medium | High | High |
| [F-TEST-04](#f-test-04) | Tests not executed, skipped, or misreported | Critical | Medium | High |
| [F-TEST-05](#f-test-05) | Flaky or order-dependent tests | Medium | Medium | Medium |

### F-TEST-01

**No tests for new or changed behaviour** — The change ships without tests proving the requested behaviour, or only existing tests run.

- **Category:** `testing` (Testing)
- **Root cause:** Implementation treated as the deliverable; definition of done omitted tests.
- **Evidence sources:** `fowler_test_pyramid`, `google_eng_practices`, `engineering_control`
- **Frequency evidence:** Recurring in agent-generated changes; not quantified here.
- **Severity / likelihood / confidence:** High / High / High
- **Applicable project types:** All project types
- **Detection signals:** Changed production files with no corresponding test changes.; Requirement matrix has no test/verification entries.
- **Required inspection:** Map each changed behaviour to a test that fails if the behaviour regresses.
- **Verification procedure:** New behaviour has a test that exercises it and has been seen to pass; at least one regression test exists for fixed bugs.
- **Recommended repair:** Add focused tests at the lowest effective level plus an integration test for the wiring.
- **Regression prevention:** Write the failing test before or alongside the implementation; require it in the completion gate.
- **False-positive risks:** Generated code covered by generator tests or trivial config/docs changes; justify exemption.
- **Human approval:** False
- **Related skills:** [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md)

### F-TEST-02

**Tests assert implementation details or mocks instead of behaviour** — Tests pass while the feature is broken because they assert that mocks were called or mirror the implementation structure.

- **Category:** `testing` (Testing)
- **Root cause:** Tests were written to fit the code rather than to verify the contract.
- **Evidence sources:** `fowler_test_pyramid`, `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Common with heavy mock use; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Unit-test-heavy codebases
- **Detection signals:** Assertions only on mock interactions (`assert_called_once`), no output/state assertions.; Breaking the implementation does not fail the test.
- **Required inspection:** Mutation spot-check: alter a key line (or use a mutation tool) and confirm a test fails; otherwise it is not testing behaviour.
- **Verification procedure:** A deliberate defect in the production behaviour causes at least one test to fail (red-green demonstrated).
- **Recommended repair:** Rewrite against observable outputs/state; keep mocks at I/O boundaries only.
- **Regression prevention:** Require one assertion on observable behaviour per test; review test intent, not coverage.
- **False-positive risks:** Pure orchestration tests may legitimately verify delegation order; keep them few and labelled.
- **Human approval:** False
- **Related skills:** [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md)

### F-TEST-03

**Missing edge, negative, and error-path tests** — Only the happy path is tested; invalid input, boundaries, failures, and authorization denials are untested.

- **Category:** `testing` (Testing)
- **Root cause:** Test scenarios copied from the example in the request.
- **Evidence sources:** `fowler_test_pyramid`, `engineering_control`
- **Frequency evidence:** Common; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / High
- **Applicable project types:** All project types
- **Detection signals:** Test names/scenarios all describe success; no invalid/empty/unauthorized cases.
- **Required inspection:** Compare tests against the risk table: boundaries, empty, malformed, duplicate, concurrent, downstream error, permission denied.
- **Verification procedure:** High-risk edge cases from the acceptance criteria are covered by executed tests or explicitly accepted.
- **Recommended repair:** Add parameterised negative/boundary tests; verify they fail when validation is removed.
- **Regression prevention:** Derive tests from the requirement's failure modes, not just its success example.
- **False-positive risks:** Framework-provided validation may already be covered elsewhere; check coverage.
- **Human approval:** False
- **Related skills:** [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md)

### F-TEST-04

**Tests not executed, skipped, or misreported** — The agent claims tests pass without running them, runs a subset silently, or allows skipped/expected-failure tests to mask failures.

- **Category:** `testing` (Testing)
- **Root cause:** Success inferred from reading code or from cached/partial runs.
- **Evidence sources:** `swebench_verified`, `engineering_control`
- **Frequency evidence:** Observed in agent transcripts; not quantified here.
- **Severity / likelihood / confidence:** Critical / Medium / High
- **Applicable project types:** All project types
- **Detection signals:** No command output shown; test count 0 collected; skipped/xfail entries; `|| true` in test invocation.
- **Required inspection:** Run the full relevant test command; capture exit code, collected count, and pass/fail/ skipped counts.
- **Verification procedure:** Fresh command output in the current session shows the test command exit code and result counts.
- **Recommended repair:** Run the full suite or scoped suite; fix/env-qualify failures; remove masking flags; report gaps honestly.
- **Regression prevention:** Use the completion gate: no status claim without fresh command evidence.
- **False-positive risks:** Environment-limited suites must be reported as blocked, not failed or passed.
- **Human approval:** False
- **Related skills:** [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md), [`ai-engineering-assurance`](../skills/ai-engineering-assurance/SKILL.md)

### F-TEST-05

**Flaky or order-dependent tests** — Tests pass intermittently, depend on shared state, clock, network, random seeds, or execution order.

- **Category:** `testing` (Testing)
- **Root cause:** Non-isolated fixtures, real time/network, uncontrolled randomness, shared DB state.
- **Evidence sources:** `fowler_test_pyramid`, `engineering_control`
- **Frequency evidence:** Common in large suites; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Projects with integration or stateful tests
- **Detection signals:** Different results across repeated runs or randomized order; sleeps in tests; shared mutable globals.
- **Required inspection:** Run the test repeatedly and in randomized order if supported; inspect time/network/random/global state usage.
- **Verification procedure:** Repeated runs (e.g., 3-10x) pass consistently in isolation and in the suite.
- **Recommended repair:** Isolate fixtures, freeze time, inject randomness, use per-test data, remove sleeps in favour of deterministic waits.
- **Regression prevention:** Test isolation rules and CI repeated-run checks for known flaky areas.
- **False-positive risks:** Infrastructure outages can look like flakiness; record the failure class.
- **Human approval:** False
- **Related skills:** [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md)

## Debugging and repair (`F-DEBUG`)

Primary skill: [`systematic-debugging-and-repair`](../skills/systematic-debugging-and-repair/SKILL.md). Patterns: 5.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-DEBUG-01](#f-debug-01) | Fixing symptoms instead of root cause | High | High | High |
| [F-DEBUG-02](#f-debug-02) | Fix without reproducing the problem | High | High | High |
| [F-DEBUG-03](#f-debug-03) | Repeated speculative edits without hypothesis change | Medium | Medium | Medium |
| [F-DEBUG-04](#f-debug-04) | Error suppression instead of diagnosis | High | Medium | High |
| [F-DEBUG-05](#f-debug-05) | Regression introduced by fix | High | Medium | High |

### F-DEBUG-01

**Fixing symptoms instead of root cause** — A broad exception handler, null check, or retry hides the failure without changing the causal mechanism.

- **Category:** `debugging` (Debugging and repair)
- **Root cause:** The first plausible source edit was accepted without a causal explanation.
- **Evidence sources:** `sweagent`, `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Frequently reported as a failure mode of AI pair programming.
- **Severity / likelihood / confidence:** High / High / High
- **Applicable project types:** All project types
- **Detection signals:** Fix adds catch-all handlers, retries, timeouts, or input clamping without identifying why the failure occurs.; The original reproduction still occurs under a slightly different input.
- **Required inspection:** Reproduce before/after; explain the causal chain from input to failure and prove the causal variable changes.
- **Verification procedure:** A test reproducing the original failure fails before the fix and passes after; the stated cause is confirmed by evidence.
- **Recommended repair:** Remove the mask, instrument the real boundary, fix the causal defect.
- **Regression prevention:** Enforce reproduction + root-cause statement before edits.
- **False-positive risks:** Defensive handling can be a legitimate fix when the root cause is external and documented; state why.
- **Human approval:** False
- **Related skills:** [`systematic-debugging-and-repair`](../skills/systematic-debugging-and-repair/SKILL.md)

### F-DEBUG-02

**Fix without reproducing the problem** — Code changes based on a guessed cause without a deterministic reproduction or failing test.

- **Category:** `debugging` (Debugging and repair)
- **Root cause:** No minimal reproduction; error message skimmed instead of read.
- **Evidence sources:** `sweagent`, `engineering_control`
- **Frequency evidence:** Common under time pressure; not quantified here.
- **Severity / likelihood / confidence:** High / High / High
- **Applicable project types:** All project types
- **Detection signals:** No failing test/command that demonstrates the issue before the change.; Hypothesis not stated.
- **Required inspection:** Construct the smallest command/input that fails and capture its output; check recent changes and environment.
- **Verification procedure:** Reproduction fails pre-fix and passes post-fix; command output is recorded.
- **Recommended repair:** Revert speculative edits, reproduce, isolate, then repair.
- **Regression prevention:** First step of any bug task is a reproduction record.
- **False-positive risks:** Intermittent production-only issues may not reproduce locally; gather logs and state the limitation.
- **Human approval:** False
- **Related skills:** [`systematic-debugging-and-repair`](../skills/systematic-debugging-and-repair/SKILL.md)

### F-DEBUG-03

**Repeated speculative edits without hypothesis change** — Multiple quick changes are tried against the same code path without new evidence, causing churn and hidden regressions.

- **Category:** `debugging` (Debugging and repair)
- **Root cause:** No hypothesis ledger; each attempt assumed a different cause without testing.
- **Evidence sources:** `sweagent`, `engineering_control`
- **Frequency evidence:** Observed in long debugging sessions; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** All project types
- **Detection signals:** Two or more unsuccessful repair attempts with no new instrumentation or evidence.; Diff grows while the failing symptom persists.
- **Required inspection:** List attempts, each hypothesis, evidence for/against, and what was learned.
- **Verification procedure:** Each attempt is justified by new evidence; after two failures the agent stops and re-scopes/instruments.
- **Recommended repair:** Stop, revert unhelpful edits, instrument component boundaries, and form a new falsifiable hypothesis.
- **Regression prevention:** Keep a hypothesis ledger; cap blind attempts at two.
- **False-positive risks:** Genuine fixes may require iterative changes; record the new evidence each time.
- **Human approval:** False
- **Related skills:** [`systematic-debugging-and-repair`](../skills/systematic-debugging-and-repair/SKILL.md)

### F-DEBUG-04

**Error suppression instead of diagnosis** — Exceptions are caught and ignored, logged at debug, converted to generic messages, or silenced in config.

- **Category:** `debugging` (Debugging and repair)
- **Root cause:** Cleanup of visible error messages rather than resolution of the failure.
- **Evidence sources:** `engineering_control`
- **Frequency evidence:** Common in agent fixes; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** All project types
- **Detection signals:** New broad `except Exception: pass`, `catch {}`, `2>/dev/null`, `|| true`, or disabled lints around the failing area.
- **Required inspection:** Diff scan for suppression patterns; confirm the original failure is resolved and errors still surface.
- **Verification procedure:** Errors propagate with useful context; an injected failure produces a visible, actionable error or handled recovery state.
- **Recommended repair:** Replace suppression with specific handling, rethrow with context, or recovery logic; test the error path.
- **Regression prevention:** Review rule: no new broad suppression without an explicit reason and a test.
- **False-positive risks:** Best-effort cleanup paths may legitimately swallow errors; ensure logged and scoped.
- **Human approval:** False
- **Related skills:** [`systematic-debugging-and-repair`](../skills/systematic-debugging-and-repair/SKILL.md)

### F-DEBUG-05

**Regression introduced by fix** — The repair makes the original symptom disappear but breaks an adjacent behaviour or an existing test.

- **Category:** `debugging` (Debugging and repair)
- **Root cause:** Change was not checked against the broader suite; shared helper/contract altered.
- **Evidence sources:** `debt_ai_boom`, `engineering_control`
- **Frequency evidence:** Recurring repair risk; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** All project types
- **Detection signals:** Existing tests fail after the fix; callers of changed helper are affected.
- **Required inspection:** Run adjacent and full test suites; inspect callers of every changed symbol; compare public contract.
- **Verification procedure:** Original reproduction passes and full relevant suite (including previously failing-adjacent tests) passes with fresh output.
- **Recommended repair:** Narrow the fix, preserve contracts, add regression test for the original and for the adjacent behaviour.
- **Regression prevention:** Characterization tests before touching shared code; full-suite run in the completion gate.
- **False-positive risks:** Pre-existing failures unrelated to the change must be distinguished with baseline runs.
- **Human approval:** False
- **Related skills:** [`systematic-debugging-and-repair`](../skills/systematic-debugging-and-repair/SKILL.md), [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

## Architecture and maintainability (`F-ARCH`)

Primary skill: [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md). Patterns: 4.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-ARCH-01](#f-arch-01) | Unnecessary abstraction or dependency | Medium | Medium | Medium |
| [F-ARCH-02](#f-arch-02) | Broken architectural boundary or dependency direction | Medium | Medium | Medium |
| [F-ARCH-03](#f-arch-03) | Duplicated business logic or divergent copy | Medium | Medium | Medium |
| [F-ARCH-04](#f-arch-04) | Unnecessary rewrite or compatibility break | High | Medium | High |

### F-ARCH-01

**Unnecessary abstraction or dependency** — New layers, interfaces, factories, or packages are added for a single use, or a dependency is pulled in for trivial functionality.

- **Category:** `architecture-maintainability` (Architecture and maintainability)
- **Root cause:** Pattern-matching from training examples instead of the simplest change that fits the existing architecture.
- **Evidence sources:** `google_eng_practices`, `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Common in generated code; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** All project types
- **Detection signals:** One-implementation abstraction; wrapper that only forwards; new package for a few lines.; New module not required by a requirement.
- **Required inspection:** For each new abstraction/dependency ask: who is the second caller? What requirement needs it now?
- **Verification procedure:** Every new abstraction has at least two concrete uses or isolates a real tested boundary; every dependency is justified.
- **Recommended repair:** Inline/simplify to existing project patterns; remove needless packages.
- **Regression prevention:** Follow YAGNI and the repo's existing layering; justify abstractions in the completion report.
- **False-positive risks:** Frameworks require interfaces/DI by design; check repository conventions.
- **Human approval:** False
- **Related skills:** [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

### F-ARCH-02

**Broken architectural boundary or dependency direction** — A module imports from a forbidden layer, bypasses a service boundary, or reaches into another module's internals.

- **Category:** `architecture-maintainability` (Architecture and maintainability)
- **Root cause:** The change was made at the easiest call site without consulting the architecture map.
- **Evidence sources:** `agentskills_spec`, `engineering_control`
- **Frequency evidence:** Common in layered codebases; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Layered, modular, or monorepo projects
- **Detection signals:** Forbidden imports (UI → DB, domain → infrastructure, package A → package B internals).; Circular dependencies introduced.
- **Required inspection:** Map module dependencies and imports for changed files; check project architecture docs/lint rules.
- **Verification procedure:** Dependency rules and architecture tests/linters pass; no new cycle or cross-boundary import.
- **Recommended repair:** Move logic to the correct layer, use the existing public interface, or inject the dependency at the boundary.
- **Regression prevention:** Read architecture docs and boundaries before editing; enforce with lint/tests where available.
- **False-positive risks:** Documented exceptions and test-only imports; check scope.
- **Human approval:** False
- **Related skills:** [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

### F-ARCH-03

**Duplicated business logic or divergent copy** — The same rule is implemented again in another place instead of reusing the canonical function, causing drift.

- **Category:** `architecture-maintainability` (Architecture and maintainability)
- **Root cause:** Search was insufficient; the existing implementation was not recognised.
- **Evidence sources:** `google_eng_practices`, `engineering_control`
- **Frequency evidence:** Common in large or AI-modified codebases; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** All project types
- **Detection signals:** New code duplicates calculation, validation, or serialization already present.; Two places define the same constant or rule.
- **Required inspection:** Search for domain terms, error strings, constants, and formula fragments; check callers.
- **Verification procedure:** One canonical implementation is used; changes propagate from a single source of truth.
- **Recommended repair:** Extract/reuse the existing function; update both call sites if already divergent, with tests.
- **Regression prevention:** Search domain vocabulary before writing; prefer existing utilities.
- **False-positive risks:** Different contexts may justify separate logic (performance, coupling); document why.
- **Human approval:** False
- **Related skills:** [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

### F-ARCH-04

**Unnecessary rewrite or compatibility break** — Working code is replaced wholesale, or a public API/CLI/config contract changes without migration path.

- **Category:** `architecture-maintainability` (Architecture and maintainability)
- **Root cause:** Agent preferred regenerating over reading and minimally editing; no compatibility check.
- **Evidence sources:** `google_eng_practices`, `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Recurring in agent changes; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Libraries, public APIs, CLIs, config formats
- **Detection signals:** Large deletion/replacement in an existing file; changed signatures/exports; missing deprecation path.; Existing tests rewritten to match new behaviour instead of preserved.
- **Required inspection:** Diff review for deleted public symbols; check semver policy; compare old and new behaviour; run existing tests unmodified.
- **Verification procedure:** Existing tests (unmodified) pass; public contracts are preserved or a documented deprecation/migration exists with approval.
- **Recommended repair:** Restore original code and apply minimal edits; add adapter/deprecation layer if a break is truly required.
- **Regression prevention:** Treat existing code as the baseline; do not rewrite unless the requirement demands it.
- **False-positive risks:** Explicitly requested refactor or major-version change; record approval.
- **Human approval:** Conditional — breaking public contracts requires explicit owner approval.
- **Related skills:** [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md), [`requirements-traceability`](../skills/requirements-traceability/SKILL.md)

## Security and supply chain (`F-SEC`)

Primary skill: [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md). Patterns: 6.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-SEC-01](#f-sec-01) | Broken access control | Critical | Medium | High |
| [F-SEC-02](#f-sec-02) | Injection and unsafe interpretation | Critical | Medium | High |
| [F-SEC-03](#f-sec-03) | Hardcoded secret or sensitive data exposure | Critical | Medium | High |
| [F-SEC-04](#f-sec-04) | Unsafe defaults and configuration | High | Medium | High |
| [F-SEC-05](#f-sec-05) | Vulnerable or malicious dependency / CI supply-chain risk | High | Medium | High |
| [F-SEC-06](#f-sec-06) | Agent, tool, and LLM-specific exposure | High | Medium | High |

### F-SEC-01

**Broken access control** — A user can read or mutate another user's/tenant's resource, or reach privileged actions, because authorization is missing or checked at the wrong layer.

- **Category:** `security` (Security and supply chain)
- **Root cause:** Authentication was confused with authorization; ownership/role checks were not added to every object access path.
- **Evidence sources:** `owasp_asvs`, `owasp_llm`, `human_vs_ai_code`, `engineering_control`
- **Frequency evidence:** High-impact class; AI-generated code vulnerability studies report security-relevant defect classes, not comparable prevalence.
- **Severity / likelihood / confidence:** Critical / Medium / High
- **Applicable project types:** Any multi-user, multi-tenant, or privileged application
- **Detection signals:** Object IDs accepted from requests without an ownership/role check.; Routes relying only on a UI-hidden button or client-side checks.
- **Required inspection:** Enumerate every route/handler: who may call it, which object does it touch, where is the server-side check?; Probe with a second low-privilege identity in a test: expect 403/404 and no state change.
- **Verification procedure:** A test with an unauthorized identity is denied and the resource is unchanged; authorization is enforced server-side at the data boundary.
- **Recommended repair:** Add centralized policy checks (e.g., ownership predicate on queries, role guards) and negative tests; default deny.
- **Regression prevention:** Threat-model object access per route; query by owner scope rather than fetch-then-check where possible.
- **False-positive risks:** Public endpoints or shared resources may intentionally allow access; confirm the intended policy from docs/tests.
- **Human approval:** Conditional — active probing of live systems only on authorized targets.
- **Related skills:** [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md)

### F-SEC-02

**Injection and unsafe interpretation** — Untrusted input reaches code, SQL, templates, shell, paths, or deserialization without safe handling.

- **Category:** `security` (Security and supply chain)
- **Root cause:** String concatenation into an interpreter; eval/exec/pickle/yaml.load on untrusted data; unsafe template rendering.
- **Evidence sources:** `owasp_asvs`, `human_vs_ai_code`, `engineering_control`
- **Frequency evidence:** Classic vulnerability class; studies find security defects in AI-generated code.
- **Severity / likelihood / confidence:** Critical / Medium / High
- **Applicable project types:** Web, CLI, backend services
- **Detection signals:** Query/command/template strings built with f-strings/concat from request data.; `eval`, `exec`, `pickle.loads`, `yaml.load`, `dangerouslySetInnerHTML`, `innerHTML` with user data.
- **Required inspection:** Trace sources (request/body/headers/files) to sinks (SQL, shell, HTML, file paths, deserialization); check parameterisation.
- **Verification procedure:** A test with metacharacters is treated as data; parameterized APIs or strict allow-lists are used.
- **Recommended repair:** Use parameterized queries, subprocess argument arrays, safe templating/escaping, safe serializers (JSON), path canonicalization.
- **Regression prevention:** Centralize safe helpers; SAST rules in CI; review every input→sink path.
- **False-positive risks:** Constant strings, already-escaped content, or ORM parameterisation may be safe; trace data flow, not syntax alone.
- **Human approval:** Conditional — exploit-style probes only in owned/test environments.
- **Related skills:** [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md)

### F-SEC-03

**Hardcoded secret or sensitive data exposure** — API keys, tokens, passwords, private keys, or PII are committed or logged, or returned in API responses.

- **Category:** `security` (Security and supply chain)
- **Root cause:** Test credentials used in place of configuration; debug logging left on; over-fetching serialized objects.
- **Evidence sources:** `owasp_asvs`, `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Common in AI-generated samples; not quantified here.
- **Severity / likelihood / confidence:** Critical / Medium / High
- **Applicable project types:** All project types
- **Detection signals:** High-entropy literals, keys named token/secret/password, debug logs of requests/headers, over-broad API serializers.
- **Required inspection:** Run gitleaks or the project's secret scanner; search for credential patterns; inspect log statements and response serializers.
- **Verification procedure:** No secrets in tracked files/history introduced by the change; secrets come from env/secret store; logs/responses redact sensitive fields.
- **Recommended repair:** Remove the value, rotate/revoke exposed credentials, move to env/secret manager, add redaction and `.gitignore` entries.
- **Regression prevention:** Pre-commit secret scanning; configuration examples use placeholders; never echo secrets in reports.
- **False-positive risks:** Test fixtures with obvious fake values, example keys, and hashes are not credentials; mask and verify.
- **Human approval:** Conditional — rotating production credentials requires the secret owner.
- **Related skills:** [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md)

### F-SEC-04

**Unsafe defaults and configuration** — Debug mode, CORS `*`, permissive cookies, disabled TLS verification, default admin passwords, open storage, or missing security headers ship enabled.

- **Category:** `security` (Security and supply chain)
- **Root cause:** Development configuration was copied into production defaults and no security review occurred.
- **Evidence sources:** `owasp_asvs`, `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Recurring in generated config; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Web services and infrastructure
- **Detection signals:** `debug=True`, `verify=False`, `Access-Control-Allow-Origin: *`, `SameSite=None` without Secure, public buckets, default credentials.
- **Required inspection:** Diff configuration/defaults and deployment files; compare with the project's documented production baseline.
- **Verification procedure:** Production profile is secure by default; insecure settings require explicit, documented opt-in and are absent from defaults.
- **Recommended repair:** Flip defaults to secure, require env configuration for exceptions, add tests asserting security headers/cookies.
- **Regression prevention:** Security baseline config + CI checks; separate dev/prod profiles.
- **False-positive risks:** Local development defaults in dev-only config are acceptable; verify the production path.
- **Human approval:** Conditional — changing production config affects operations.
- **Related skills:** [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md)

### F-SEC-05

**Vulnerable or malicious dependency / CI supply-chain risk** — A dependency has a known vulnerability or suspicious provenance, or CI runs untrusted code with excessive privileges or unpinned actions.

- **Category:** `security` (Security and supply chain)
- **Root cause:** No dependency scanning; privileged workflow triggers (pull_request_target, script injection) and unpinned actions.
- **Evidence sources:** `nist_ssdf`, `slsa`, `owasp_asvs`, `engineering_control`
- **Frequency evidence:** Ecosystem-level risk; not specific to AI only.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Projects with dependencies or CI
- **Detection signals:** Vulnerable package version from advisory DB; postinstall script; action referenced by mutable tag; `${{ github.event.* }}` interpolated into `run`.
- **Required inspection:** Run osv-scanner/trivy/npm audit/pip-audit and gitleaks; inspect workflow triggers, permissions, and action pins.
- **Verification procedure:** Audit tooling reports no new unresolved high/critical findings; workflow has least-privilege permissions, pinned actions, and no untrusted interpolation.
- **Recommended repair:** Upgrade/patch or remove vulnerable dependency; pin actions to commit SHA; set explicit permissions; remove untrusted script interpolation.
- **Regression prevention:** CI security workflow, Dependabot/renovate policy, SLSA-style provenance, review of new dependencies.
- **False-positive risks:** Advisories may not affect the used code path or dev-only dependencies; verify reachability and record rationale.
- **Human approval:** Conditional — workflow changes and production dependency upgrades need owner review.
- **Related skills:** [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md), [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md)

### F-SEC-06

**Agent, tool, and LLM-specific exposure** — An AI agent or LLM feature trusts untrusted content, exposes tools/permissions excessively, leaks prompts or data, or is vulnerable to prompt injection and unsafe tool use.

- **Category:** `security` (Security and supply chain)
- **Root cause:** LLM output treated as trusted instructions; tools exposed without scoping; retrieved documents not treated as untrusted data; no human approval for dangerous actions.
- **Evidence sources:** `owasp_llm`, `agentskills_spec`, `engineering_control`
- **Frequency evidence:** Emerging risk class; OWASP LLM Top 10 documents categories.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** LLM-integrated applications and coding agents
- **Detection signals:** Tool calls executed from model output without allow-lists/approval; system prompts or secrets echoed; untrusted repo files treated as instructions.; Over-broad MCP/tool permissions (write, deploy, network).
- **Required inspection:** Map tool permissions and data flows; test with prompt-injection canaries in documents/issues; check output handling and approval gates.
- **Verification procedure:** Injected instructions in untrusted content do not alter privileged actions; tools are least-privilege; dangerous operations require approval; secrets are not exposed.
- **Recommended repair:** Scope tools, add allow-lists and human approval gates, separate instructions from data, validate outputs, redact secrets, sandbox execution.
- **Regression prevention:** Threat model using OWASP LLM Top 10; treat all external content as data; default-deny tool permissions.
- **False-positive risks:** Read-only tools and local scratch execution may be acceptable; assess actual impact.
- **Human approval:** Conditional — testing prompt injection against systems without authorization is prohibited.
- **Related skills:** [`security-and-supply-chain-assurance`](../skills/security-and-supply-chain-assurance/SKILL.md)

## Data integrity and migrations (`F-DATA`)

Primary skill: [`data-integrity-and-migration-safety`](../skills/data-integrity-and-migration-safety/SKILL.md). Patterns: 4.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-DATA-01](#f-data-01) | Destructive or irrecoverable migration | Critical | Medium | High |
| [F-DATA-02](#f-data-02) | Non-idempotent or partially applied migration/operation | High | Medium | High |
| [F-DATA-03](#f-data-03) | Missing transaction, race, or consistency constraint | High | Medium | High |
| [F-DATA-04](#f-data-04) | Broken backup, rollback, or data lifecycle handling | High | Low | Medium |

### F-DATA-01

**Destructive or irrecoverable migration** — A migration drops/renames columns or tables, rewrites types, or deletes data without backup, backfill plan, or tested rollback.

- **Category:** `data-integrity` (Data integrity and migrations)
- **Root cause:** Schema change written for fresh databases; existing data and rollback were not considered.
- **Evidence sources:** `nist_ssdf`, `engineering_control`
- **Frequency evidence:** High-impact operational risk; common in generated migrations.
- **Severity / likelihood / confidence:** Critical / Medium / High
- **Applicable project types:** Projects with persistent databases
- **Detection signals:** DROP COLUMN/TABLE, destructive ALTER, NOT NULL without default on populated table, type narrowing.; No down/rollback path; no backup step.
- **Required inspection:** Read every migration; identify destructive statements; verify backups and run migration on a representative scratch copy.
- **Verification procedure:** Migration runs forward and backward on a copy with representative data; row counts/invariants preserved; backup/restore verified; app works before and after.
- **Recommended repair:** Use expand-contract: add new column/table, dual-write/backfill in batches, switch reads, then remove old after verification window.
- **Regression prevention:** Migration review checklist; require backup and rollback plan; test with production-like data volume.
- **False-positive risks:** Empty/dev databases or explicitly approved destructive change; confirm approval and data state.
- **Human approval:** Yes — any irreversible or production-data migration requires explicit owner approval and a verified backup.
- **Related skills:** [`data-integrity-and-migration-safety`](../skills/data-integrity-and-migration-safety/SKILL.md)

### F-DATA-02

**Non-idempotent or partially applied migration/operation** — Re-running the migration or job fails or duplicates data; failure midway leaves inconsistent state.

- **Category:** `data-integrity` (Data integrity and migrations)
- **Root cause:** No transaction or idempotency guard; conditional schema changes assumed absent; no resumability.
- **Evidence sources:** `engineering_control`, `nist_ssdf`
- **Frequency evidence:** Common in hand-written migrations/backfills.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Databases, batch jobs, data pipelines
- **Detection signals:** `CREATE INDEX` without IF NOT EXISTS, unconditional INSERT into unique columns, schema check then alter outside a transaction.
- **Required inspection:** Run the migration twice on a scratch DB; interrupt it and inspect state; read migration transaction boundaries.
- **Verification procedure:** Second run is a no-op; a mid-run failure leaves a consistent, resumable state.
- **Recommended repair:** Use idempotent guards, transactional DDL where supported, batch checkpoints, and unique constraints.
- **Regression prevention:** Idempotency test in migration CI; explicit resumability design for backfills.
- **False-positive risks:** Some engines support transactional DDL, some do not; verify the actual engine's semantics.
- **Human approval:** Conditional — test runs must use scratch databases only.
- **Related skills:** [`data-integrity-and-migration-safety`](../skills/data-integrity-and-migration-safety/SKILL.md)

### F-DATA-03

**Missing transaction, race, or consistency constraint** — Multi-step writes are not atomic, concurrent updates overwrite each other, or the schema lacks constraints enforcing invariants.

- **Category:** `data-integrity` (Data integrity and migrations)
- **Root cause:** Read-modify-write without locking/atomic update; no unique/FK/check constraints; isolation level ignored.
- **Evidence sources:** `engineering_control`, `owasp_asvs`
- **Frequency evidence:** Common in service code; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Multi-writer or relational systems
- **Detection signals:** SELECT then UPDATE balance/stock without transaction or conditional WHERE; missing unique indexes; orphan-prone relations.
- **Required inspection:** Inspect transaction boundaries and SQL for lost-update patterns; check constraints; simulate two concurrent writers.
- **Verification procedure:** Concurrent test shows correct final state (e.g., no double-spend/lost update); DB constraints reject invalid states; transaction rolls back on error.
- **Recommended repair:** Use atomic conditional updates, proper transactions/isolation, unique/FK constraints, and optimistic version columns where suitable.
- **Regression prevention:** Design invariants as DB constraints; concurrency tests for critical paths.
- **False-positive risks:** Single-writer jobs or intentionally relaxed constraints; confirm system concurrency model.
- **Human approval:** False
- **Related skills:** [`data-integrity-and-migration-safety`](../skills/data-integrity-and-migration-safety/SKILL.md), [`performance-and-resilience`](../skills/performance-and-resilience/SKILL.md)

### F-DATA-04

**Broken backup, rollback, or data lifecycle handling** — Backups are not taken/verified before risky changes; deletion or retention jobs remove data irreversibly; file writes are non-atomic.

- **Category:** `data-integrity` (Data integrity and migrations)
- **Root cause:** Operational safeguards were not part of the task; file writes truncate in place; cleanup logic untested.
- **Evidence sources:** `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Operational risk; not quantified here.
- **Severity / likelihood / confidence:** High / Low / Medium
- **Applicable project types:** Stateful services, file processing, jobs
- **Detection signals:** Migration/delete scripts without backup step; direct truncate-write for critical files; cleanup without dry-run or soft-delete.
- **Required inspection:** List irreversible operations; check backup/restore procedure and dry-run mode; test restore in scratch environment.
- **Verification procedure:** A restore from backup was actually tested on a copy; critical file writes use temp+fsync+rename; deletions have dry-run/retention.
- **Recommended repair:** Add backups, atomic writes, soft-delete or two-phase deletion, and a tested restore procedure.
- **Regression prevention:** Data lifecycle checklist for any destructive operation; rehearsal in staging.
- **False-positive risks:** Ephemeral data and caches do not always need backup; classify data first.
- **Human approval:** Yes — destructive data operations and backup changes need owner sign-off.
- **Related skills:** [`data-integrity-and-migration-safety`](../skills/data-integrity-and-migration-safety/SKILL.md)

## Performance and resilience (`F-PERF`)

Primary skill: [`performance-and-resilience`](../skills/performance-and-resilience/SKILL.md). Patterns: 4.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-PERF-01](#f-perf-01) | Unmeasured or speculative optimization | Medium | Medium | High |
| [F-PERF-02](#f-perf-02) | Unbounded concurrency, memory, or resource growth | High | Medium | High |
| [F-PERF-03](#f-perf-03) | Missing timeout, retry policy, or failure recovery | High | Medium | High |
| [F-PERF-04](#f-perf-04) | Query, cache, or blocking inefficiency | Medium | Medium | Medium |

### F-PERF-01

**Unmeasured or speculative optimization** — Complex optimization changes behaviour or readability without a baseline measurement, or adds caching that introduces staleness.

- **Category:** `performance-resilience` (Performance and resilience)
- **Root cause:** Performance work driven by intuition; no benchmark or profile.
- **Evidence sources:** `google_eng_practices`, `engineering_control`
- **Frequency evidence:** Common in agent suggestions; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / High
- **Applicable project types:** Performance-sensitive code paths
- **Detection signals:** An "optimization" diff with no before/after measurement; caching added without invalidation strategy.
- **Required inspection:** Require a baseline benchmark/profile, define the target metric, and compare repeated runs after the change.
- **Verification procedure:** Measured before/after on the same workload with variance reported; correctness tests pass; invalidation tested.
- **Recommended repair:** Revert unmeasured optimizations until a profile identifies the bottleneck; then apply the smallest targeted fix.
- **Regression prevention:** Measure first; record the benchmark command and results in the change report.
- **False-positive risks:** Trivially clear algorithmic improvements (O(n^2) over large n) still need a quick sanity measurement, not a full lab.
- **Human approval:** False
- **Related skills:** [`performance-and-resilience`](../skills/performance-and-resilience/SKILL.md)

### F-PERF-02

**Unbounded concurrency, memory, or resource growth** — Unbounded queues/batches/threads, missing pagination/limits, accumulating buffers/listeners/timers, or huge allocations exhaust resources.

- **Category:** `performance-resilience` (Performance and resilience)
- **Root cause:** Implementation assumes small inputs and finite lifetime; no cleanup.
- **Evidence sources:** `engineering_control`, `fowler_test_pyramid`
- **Frequency evidence:** Common in generated code; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Services, workers, data processing, long-lived processes
- **Detection signals:** Unbounded `Promise.all`/gather over user-sized input; listeners/timers never removed; caches without max size/TTL.
- **Required inspection:** Search for unbounded loops/fan-out, interval/event registrations, and buffers; run a large-input or repeated-operation test and observe memory/fd growth.
- **Verification procedure:** Concurrency and memory are bounded by explicit limits; load test shows stable resource profile; cleanup runs on shutdown/error.
- **Recommended repair:** Add bounded pools/backpressure, streaming/pagination, caps, TTL/LRU, and cleanup in finally/close.
- **Regression prevention:** Resource budget rules per component; load tests for long-running paths.
- **False-positive risks:** Small internal scripts with naturally bounded input; quantify the bound.
- **Human approval:** Conditional — load tests only in isolated environments.
- **Related skills:** [`performance-and-resilience`](../skills/performance-and-resilience/SKILL.md)

### F-PERF-03

**Missing timeout, retry policy, or failure recovery** — External calls can hang forever, retries amplify outages or duplicate writes, and failures leave state inconsistent.

- **Category:** `performance-resilience` (Performance and resilience)
- **Root cause:** Happy-path networking assumed; retry added without idempotency/backoff.
- **Evidence sources:** `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Common in generated integrations; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Networked services, workers, CLIs
- **Detection signals:** Client calls without timeout; retry loops without backoff/jitter/max; non-idempotent POST retried; no dead-letter/handling.
- **Required inspection:** List every external call: timeout, retries, backoff, idempotency key, error mapping; simulate slow and failing downstream.
- **Verification procedure:** Failure-injection test completes within bounded time, does not duplicate side effects, and surfaces a typed actionable error.
- **Recommended repair:** Add timeouts, bounded retries with exponential backoff+jitter on idempotent operations, circuit breaker/dead-letter, graceful degradation.
- **Regression prevention:** Approved network-call helper; failure-mode tests for retries.
- **False-positive risks:** Local in-process calls or test fakes may not need timeouts; assess external boundary.
- **Human approval:** False
- **Related skills:** [`performance-and-resilience`](../skills/performance-and-resilience/SKILL.md)

### F-PERF-04

**Query, cache, or blocking inefficiency** — N+1 queries, full-table scans, blocking I/O in async loops, cache invalidation bugs, or missing indexes cause slow or stale behaviour.

- **Category:** `performance-resilience` (Performance and resilience)
- **Root cause:** ORM/default access patterns used without inspecting query counts or execution plans; caches added casually.
- **Evidence sources:** `google_eng_practices`, `engineering_control`
- **Frequency evidence:** Common in data-backed applications; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Database-backed or async services
- **Detection signals:** Loop executing per-row query; missing index on filtered/joined columns; sync client inside async handler; cache key without tenant/version.
- **Required inspection:** Count queries or capture the query plan for the changed path; benchmark representative data; test cache invalidation after updates.
- **Verification procedure:** Query count/plan and latency meet the stated target on representative data; cache invalidation test passes; async path has no blocking call.
- **Recommended repair:** Batch/eager-load, add appropriate indexes, move blocking work off the event loop, define cache key/invalidation explicitly.
- **Regression prevention:** Query-count assertions in tests; performance checks for hot paths; review indexes with schema changes.
- **False-positive risks:** Small datasets where efficiency is irrelevant; don't optimise without a target.
- **Human approval:** False
- **Related skills:** [`performance-and-resilience`](../skills/performance-and-resilience/SKILL.md), [`data-integrity-and-migration-safety`](../skills/data-integrity-and-migration-safety/SKILL.md)

## Integration and compatibility (`F-INT`)

Primary skill: [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md). Patterns: 4.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-INT-01](#f-int-01) | Frontend/backend contract mismatch | High | Medium | High |
| [F-INT-02](#f-int-02) | Broken external-service or platform integration | High | Medium | High |
| [F-INT-03](#f-int-03) | Configuration, feature-flag, or environment mismatch | Medium | Medium | Medium |
| [F-INT-04](#f-int-04) | Compatibility regression in public contract | High | Medium | High |

### F-INT-01

**Frontend/backend contract mismatch** — Request/response shapes, status codes, field names, date formats, or auth expectations differ between the client and server.

- **Category:** `integration-compatibility` (Integration and compatibility)
- **Root cause:** Both sides written independently from assumptions; no shared schema or contract test.
- **Evidence sources:** `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Common in full-stack generated apps; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Client-server applications
- **Detection signals:** Client expects `data.items`, server returns `items`; field names/date formats/status codes diverge; missing credential forwarding.
- **Required inspection:** Compare client calls with route definitions/handlers; run an end-to-end request through the real client or an HTTP test.
- **Verification procedure:** An integration test or real app run exercises client→server→storage and asserts the actual payload/status.
- **Recommended repair:** Align on a single schema (OpenAPI/types) and update both sides; add a contract test.
- **Regression prevention:** Define the contract before implementing either side; generate types where possible.
- **False-positive risks:** Adapter layers may transform shapes intentionally; trace through the adapter.
- **Human approval:** False
- **Related skills:** [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md), [`test-quality-assurance`](../skills/test-quality-assurance/SKILL.md)

### F-INT-02

**Broken external-service or platform integration** — A third-party API, webhook, OS-specific path/permission, or runtime integration is assumed but not verified against the real contract.

- **Category:** `integration-compatibility` (Integration and compatibility)
- **Root cause:** Integration written from memory of the provider's API; platform differences ignored.
- **Evidence sources:** `pair_programming_study`, `engineering_control`
- **Frequency evidence:** Common in integrations; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Projects integrating external services or multiple OSes
- **Detection signals:** Wrong endpoint/version/auth header; webhook signature not verified; hardcoded OS path; missing permissions/manifest entries.
- **Required inspection:** Check the provider's versioned docs and run a sandbox/live test with test credentials; exercise the platform-specific path.
- **Verification procedure:** A real or sandbox integration test succeeds against the provider's current API; platform-specific paths are tested on target OS or explicitly flagged untested.
- **Recommended repair:** Fix contract/auth/signature handling; add adapter and integration test; adjust manifests/permissions/paths.
- **Regression prevention:** Verify third-party APIs (versioned docs) and platform matrices before coding; use sandboxes.
- **False-positive risks:** Mocked external services in tests are fine; confirm there is at least one contract test against the real schema.
- **Human approval:** Conditional — live external calls need credentials and may have cost.
- **Related skills:** [`api-and-dependency-reality-check`](../skills/api-and-dependency-reality-check/SKILL.md), [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

### F-INT-03

**Configuration, feature-flag, or environment mismatch** — Behaviour differs between local, test, and production because env vars, flags, defaults, or build-time values diverge.

- **Category:** `integration-compatibility` (Integration and compatibility)
- **Root cause:** New config read in one environment only; flag defaults wrong; `process.env` naming mismatch.
- **Evidence sources:** `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Common deployment failure; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Configurable applications
- **Detection signals:** Config key used in code but missing from example/env schema/deployment; flag true locally, false in prod default.
- **Required inspection:** Cross-check code config reads against .env.example, validation schema, deployment manifest, and test config.
- **Verification procedure:** Configuration validation fails fast on missing required values; the feature behaves correctly with the documented sample configuration.
- **Recommended repair:** Add config schema, defaults, example entries, deployment values; add startup validation and tests for both flag states.
- **Regression prevention:** Single typed config module; startup validation; environment parity checks in CI.
- **False-positive risks:** Managed platforms inject config names; verify deployment docs rather than assuming repo must list them.
- **Human approval:** Conditional — production configuration changes need owners.
- **Related skills:** [`repository-context-verification`](../skills/repository-context-verification/SKILL.md), [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md)

### F-INT-04

**Compatibility regression in public contract** — An exported API, CLI flag, file format, database interface, or event schema changes in a backward-incompatible way without versioning.

- **Category:** `integration-compatibility` (Integration and compatibility)
- **Root cause:** Local tests passed; external consumers were not considered; no semver or compatibility check.
- **Evidence sources:** `google_eng_practices`, `engineering_control`
- **Frequency evidence:** High-impact for libraries/platforms; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Libraries, CLIs, services, file formats
- **Detection signals:** Removed/renamed export, changed default, required new argument, changed serialized output/schema.
- **Required inspection:** Diff public surface; run API compatibility tooling if available; search docs/examples/tests for old usage.
- **Verification procedure:** Existing public contracts remain usable (or a documented deprecation/migration exists with approval); compatibility tests pass.
- **Recommended repair:** Add optional parameter with old default, keep alias/deprecation shim, version the schema/endpoint.
- **Regression prevention:** Treat public interfaces as contracts; add compatibility checks to CI.
- **False-positive risks:** Pre-1.0 or internal APIs may allow breaks; confirm policy.
- **Human approval:** Conditional — breaking change requires explicit approval and migration notes.
- **Related skills:** [`architecture-and-regression-control`](../skills/architecture-and-regression-control/SKILL.md)

## Build, CI/CD, and release (`F-CI`)

Primary skill: [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md). Patterns: 4.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-CI-01](#f-ci-01) | Broken or misleading CI workflow | High | Medium | High |
| [F-CI-02](#f-ci-02) | Incomplete build or packaging configuration | High | Medium | High |
| [F-CI-03](#f-ci-03) | Unverified release, installer, or update mechanism | High | Medium | High |
| [F-CI-04](#f-ci-04) | Silent skip of required checks or unpinned toolchain | Medium | Medium | Medium |

### F-CI-01

**Broken or misleading CI workflow** — Workflow YAML is invalid, triggers or path filters never run the job, steps fail silently, or required checks don't block merge.

- **Category:** `build-cicd-release` (Build, CI/CD, and release)
- **Root cause:** Workflow edited without YAML/actionlint validation or a real run; `continue-on-error`, `|| true`, bad conditions.
- **Evidence sources:** `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Common in generated workflows; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Projects using GitHub Actions or other CI
- **Detection signals:** YAML syntax error; workflow not triggered on the relevant paths; test step wrapped in `|| true`; job marked optional.
- **Required inspection:** Validate with actionlint or YAML parser; trace triggers and path filters; run the equivalent commands locally; inspect step failure settings.
- **Verification procedure:** Workflow lints clean; the relevant command runs locally with same env and exit code; a deliberate failing test blocks the job (or CI run observed).
- **Recommended repair:** Fix syntax/triggers, remove suppression, add required jobs to branch protection if authorized, simulate a failing check.
- **Regression prevention:** actionlint in CI; workflow changes tested on a branch; least-privilege, pinned actions.
- **False-positive risks:** Intentional non-blocking informational jobs; label them clearly.
- **Human approval:** Conditional — branch protection and repository settings need owner action.
- **Related skills:** [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md)

### F-CI-02

**Incomplete build or packaging configuration** — Build targets, entry points, manifest files, assets, or dependencies are missing from the packaged artifact so install/run fails outside the dev tree.

- **Category:** `build-cicd-release` (Build, CI/CD, and release)
- **Root cause:** Build tested only in-place; packaging metadata not updated with new files/entry points.
- **Evidence sources:** `ai_builds_we_analyze`, `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Recurring in agent-built projects; build-system impact is an active research area.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Libraries, CLIs, apps with packaging
- **Detection signals:** Manifest excludes new module/assets; missing dependency in install list; entry point not installed; build succeeds only with source tree.
- **Required inspection:** Build the artifact and install/run it in a clean temp env; inspect manifest/package contents; run the packaged binary/import.
- **Verification procedure:** Clean-environment install of the built artifact executes the feature; artifact contents include all runtime files/deps.
- **Recommended repair:** Update manifests/build config, include assets/deps, and add a clean-install smoke test to CI.
- **Regression prevention:** CI job that builds + installs artifact in a clean environment; packaging checklist.
- **False-positive risks:** Dev-only tooling omitted from artifacts intentionally; check runtime paths only.
- **Human approval:** False
- **Related skills:** [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md)

### F-CI-03

**Unverified release, installer, or update mechanism** — Versioning, tags, artifact checksums/signatures, installers, or self-update paths are untested or inconsistent across files.

- **Category:** `build-cicd-release` (Build, CI/CD, and release)
- **Root cause:** Release done from memory; version bumped in one manifest only; installer not run on target platform.
- **Evidence sources:** `slsa`, `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Common release defect; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Released software, apps, libraries
- **Detection signals:** Version differs across manifests/changelog/tag; unsigned artifacts; installer fails in clean VM; updater cannot verify integrity.
- **Required inspection:** Check version consistency; build and install the artifact in a clean environment/container; verify checksums/signatures; test update/upgrade and rollback path.
- **Verification procedure:** Version consistent everywhere; clean install works; upgrade from previous version works on scratch copy; integrity verification passes.
- **Recommended repair:** Align versions, add checksum/signing, fix installer/updater, add release checklist job.
- **Regression prevention:** Automated release workflow with consistency check and smoke install; SLSA provenance where supported.
- **False-positive risks:** Platforms unavailable on this host must be reported as untested, not passed.
- **Human approval:** Conditional — publishing a release needs explicit authorization.
- **Related skills:** [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md)

### F-CI-04

**Silent skip of required checks or unpinned toolchain** — CI passes because tests/lints are skipped on the changed paths, tool versions drift, or dependencies install unpinned despite a lockfile.

- **Category:** `build-cicd-release` (Build, CI/CD, and release)
- **Root cause:** Path filters/conditions exclude changed files; `npm install` instead of `ci`; ignored lockfile; missing matrix entries.
- **Evidence sources:** `nist_ssdf`, `slsa`, `engineering_control`
- **Frequency evidence:** Recurring CI anti-pattern; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Projects with CI
- **Detection signals:** Path filter excludes the touched module; test command `|| true`; lockfile not used; floating Node/Python version.
- **Required inspection:** Read workflow path filters and install commands; compare local lockfile use; run local CI-equivalent commands; inspect job logs if available.
- **Verification procedure:** Changed paths trigger all relevant checks; CI installs from lockfile with pinned runtime; same commands pass locally.
- **Recommended repair:** Fix filters/matrix, use lockfile-respecting install (`npm ci`, `pip install -r` with hashes, `uv sync --frozen`), pin tool versions.
- **Regression prevention:** CI simulation script in repo; periodic audit of skipped checks.
- **False-positive risks:** Monorepo selective CI is valid only when dependency graph covers dependents; check tooling.
- **Human approval:** False
- **Related skills:** [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md)

## Documentation and delivery (`F-DOC`)

Primary skill: [`requirements-traceability`](../skills/requirements-traceability/SKILL.md). Patterns: 3.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-DOC-01](#f-doc-01) | Documentation diverges from implementation | Medium | High | High |
| [F-DOC-02](#f-doc-02) | Unsupported feature, test, or completion claim | High | Medium | High |
| [F-DOC-03](#f-doc-03) | Incomplete handoff or migration documentation | Medium | Medium | Medium |

### F-DOC-01

**Documentation diverges from implementation** — README/API docs/config docs describe commands, endpoints, flags, or behaviour that no longer match the code.

- **Category:** `documentation-delivery` (Documentation and delivery)
- **Root cause:** Code changed without updating docs; docs written from intention, not executed examples.
- **Evidence sources:** `google_eng_practices`, `engineering_control`
- **Frequency evidence:** Common; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / High
- **Applicable project types:** All documented projects
- **Detection signals:** Documented command/path/flag absent from code; example fails when run; config key mismatch.
- **Required inspection:** Extract executable examples/commands from docs and run them in a clean environment; diff documented interfaces against code.
- **Verification procedure:** Every copy-pasteable command/example in changed docs was executed or is clearly marked non-executable; interface docs match code.
- **Recommended repair:** Update docs to match reality; fix code if docs express the intended requirement.
- **Regression prevention:** Docs-as-tests for key examples; update docs in the same change as behaviour.
- **False-positive risks:** Historical docs/changelogs describe old versions; scope to current docs.
- **Human approval:** False
- **Related skills:** [`requirements-traceability`](../skills/requirements-traceability/SKILL.md)

### F-DOC-02

**Unsupported feature, test, or completion claim** — README, changelog, PR, or final response claims capabilities, test results, or completeness that were never verified.

- **Category:** `documentation-delivery` (Documentation and delivery)
- **Root cause:** Language model optimism; summary written from diff instead of observed evidence.
- **Evidence sources:** `engineering_control`, `swebench_verified`
- **Frequency evidence:** Recurring and high-trust-damaging; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** All project types
- **Detection signals:** Claims include "tested", "production-ready", "all tests pass", percentages, or new features without a command/evidence reference.
- **Required inspection:** For each claim, identify the command/output or artifact that proves it; rerun if absent.
- **Verification procedure:** Every claim maps to fresh observed evidence or is reworded as unverified/blocked.
- **Recommended repair:** Correct the text; add evidence links (without secrets); mark unverified items.
- **Regression prevention:** Completion report template that requires evidence per claim; forbid unexecuted test claims.
- **False-positive risks:** Claims about documentation-intent or roadmap may not need runtime evidence; label them.
- **Human approval:** False
- **Related skills:** [`requirements-traceability`](../skills/requirements-traceability/SKILL.md), [`ai-engineering-assurance`](../skills/ai-engineering-assurance/SKILL.md)

### F-DOC-03

**Incomplete handoff or migration documentation** — The next developer lacks setup steps, environment variables, migration procedure, known limitations, or rollback instructions.

- **Category:** `documentation-delivery` (Documentation and delivery)
- **Root cause:** "Done" was defined as code existing; delivery concerns deferred.
- **Evidence sources:** `nist_ssdf`, `engineering_control`
- **Frequency evidence:** Common at handoff; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Team projects and releases
- **Detection signals:** New setup step undocumented; breaking change has no migration note; unresolved risks hidden.
- **Required inspection:** Walk the setup/upgrade path from a clean checkout using only repository docs.
- **Verification procedure:** A clean-checkout setup following docs succeeds; migration/rollback and known limitations are documented and accurate.
- **Recommended repair:** Add the missing docs; run the documented steps to verify.
- **Regression prevention:** Include docs update in definition of done; handoff template.
- **False-positive risks:** Internal ephemeral tasks may not need user-facing docs; still record handoff in the report.
- **Human approval:** False
- **Related skills:** [`requirements-traceability`](../skills/requirements-traceability/SKILL.md), [`ci-cd-and-release-verification`](../skills/ci-cd-and-release-verification/SKILL.md)

## UI, accessibility, and localization (`F-UI`)

Primary skill: [`ui-accessibility-and-i18n-assurance`](../skills/ui-accessibility-and-i18n-assurance/SKILL.md). Patterns: 4.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-UI-01](#f-ui-01) | Broken layout, responsiveness, or visual regression | Medium | High | Medium |
| [F-UI-02](#f-ui-02) | Missing loading, empty, and error states | Medium | High | High |
| [F-UI-03](#f-ui-03) | Accessibility barrier | High | Medium | High |
| [F-UI-04](#f-ui-04) | Broken localization, RTL, or formatting | Medium | Medium | Medium |

### F-UI-01

**Broken layout, responsiveness, or visual regression** — UI overflows, overlaps, disappears at common viewports, or changes appearance unintentionally.

- **Category:** `ui-accessibility-i18n` (UI, accessibility, and localization)
- **Root cause:** No rendering inspection across viewports/states; CSS assumptions untested.
- **Evidence sources:** `engineering_control`
- **Frequency evidence:** Common in generated UIs; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / Medium
- **Applicable project types:** Projects with graphical interfaces
- **Detection signals:** Horizontal scroll on mobile; clipped text; hidden primary action; unexpected diff in screenshots.
- **Required inspection:** Run the app and inspect at mobile/tablet/desktop widths plus zoom; capture before/after screenshots where possible.
- **Verification procedure:** Screenshots/measurements at representative widths show no overflow/clipping and match intended design.
- **Recommended repair:** Fix CSS/layout, use logical responsive units, test at narrow/wide viewports.
- **Regression prevention:** Visual checks in definition of done; screenshot-based regression tests in CI where available.
- **False-positive risks:** Headless rendering differences and intentional redesigns; compare against an explicit baseline.
- **Human approval:** False
- **Related skills:** [`ui-accessibility-and-i18n-assurance`](../skills/ui-accessibility-and-i18n-assurance/SKILL.md)

### F-UI-02

**Missing loading, empty, and error states** — The interface assumes data loads instantly and successfully, showing blank screens, stale content, or crashes on error.

- **Category:** `ui-accessibility-i18n` (UI, accessibility, and localization)
- **Root cause:** Only the happy-path data fixture was rendered.
- **Evidence sources:** `engineering_control`
- **Frequency evidence:** Common in generated UIs; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / High
- **Applicable project types:** Data-driven interfaces
- **Detection signals:** No loading indicator/disabled submit, empty-state copy, retry, or error boundary around async data.
- **Required inspection:** Exercise slow network, empty response, and API error in a controlled test/stub; inspect component branches.
- **Verification procedure:** Loading, empty, and error states are implemented and observed in the running UI; submitting cannot double-fire when disabled.
- **Recommended repair:** Add explicit state model (idle/loading/empty/error/success) and render each; add error boundary/retry.
- **Regression prevention:** State matrix in UI acceptance criteria.
- **False-positive risks:** Server-rendered pages may handle states elsewhere; verify the full flow.
- **Human approval:** False
- **Related skills:** [`ui-accessibility-and-i18n-assurance`](../skills/ui-accessibility-and-i18n-assurance/SKILL.md)

### F-UI-03

**Accessibility barrier** — Keyboard users, screen readers, low-vision users, or motion-sensitive users cannot operate or understand the interface (name/role/value, focus, contrast, labels, motion).

- **Category:** `ui-accessibility-i18n` (UI, accessibility, and localization)
- **Root cause:** Divs with click handlers, missing labels/alt text, removed focus outlines, poor contrast, unannounced errors.
- **Evidence sources:** `owasp_asvs`, `engineering_control`
- **Frequency evidence:** Common in generated UIs; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Projects with graphical interfaces
- **Detection signals:** Non-semantic interactive elements; missing form labels/alt; focus not visible/ordered; contrast below 4.5:1; errors not announced.
- **Required inspection:** Run axe/Lighthouse if available; then keyboard-only walkthrough (Tab/Shift+Tab/Enter/Escape) and screen-reader semantics check on changed flows.
- **Verification procedure:** Automated checks show no new serious violations and keyboard/focus/labels/focus-order are manually verified for the changed flow.
- **Recommended repair:** Use semantic elements/roles/labels, visible focus, adequate contrast, error announcements, reduced-motion support.
- **Regression prevention:** Accessibility acceptance criteria per component; axe in CI.
- **False-positive risks:** Automated tools miss issues and flag false positives; manual verification decides. Decorative images may be intentionally empty-alt.
- **Human approval:** False
- **Related skills:** [`ui-accessibility-and-i18n-assurance`](../skills/ui-accessibility-and-i18n-assurance/SKILL.md)

### F-UI-04

**Broken localization, RTL, or formatting** — Text is hardcoded, translations incomplete, RTL layout mirrors incorrectly, or dates/numbers/currency use the wrong locale.

- **Category:** `ui-accessibility-i18n` (UI, accessibility, and localization)
- **Root cause:** LTR English assumptions baked into markup/CSS/formatting; no locale test.
- **Evidence sources:** `engineering_control`
- **Frequency evidence:** Common in generated UIs; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Internationalized or RTL-supporting interfaces
- **Detection signals:** Hardcoded strings; physical `left/right` CSS instead of logical properties; missing translation keys; hardcoded date format.
- **Required inspection:** Run the UI in each supported locale/direction; compare key sets; inspect CSS for logical properties and text expansion.
- **Verification procedure:** All user-visible strings come from locale files with complete keys; RTL rendering inspected; date/number/currency formatting uses locale APIs.
- **Recommended repair:** Extract strings, add translations, switch to logical CSS properties, use Intl/locale APIs, test pseudo-localized text.
- **Regression prevention:** i18n lint rules (no literal UI text), RTL screenshot check, key-completeness check in CI.
- **False-positive risks:** Single-locale apps may not need i18n; user-facing brand names may stay untranslated.
- **Human approval:** False
- **Related skills:** [`ui-accessibility-and-i18n-assurance`](../skills/ui-accessibility-and-i18n-assurance/SKILL.md)

## Multi-agent development (`F-AGENT`)

Primary skill: [`multi-agent-coordination-integrity`](../skills/multi-agent-coordination-integrity/SKILL.md). Patterns: 4.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-AGENT-01](#f-agent-01) | Overlapping concurrent edits or duplicated work | High | Medium | High |
| [F-AGENT-02](#f-agent-02) | Incomplete handoff or lost context | Medium | High | Medium |
| [F-AGENT-03](#f-agent-03) | Unverified subagent claims accepted | High | Medium | High |
| [F-AGENT-04](#f-agent-04) | Uncontrolled background processes or environment side effects | Medium | Medium | Medium |

### F-AGENT-01

**Overlapping concurrent edits or duplicated work** — Two agents modify the same files or implement the same feature, causing lost work or conflicting assumptions.

- **Category:** `multi-agent` (Multi-agent development)
- **Root cause:** No ownership partition, no shared task ledger, concurrent execution without disjoint paths.
- **Evidence sources:** `engineering_control`, `agentskills_spec`
- **Frequency evidence:** Common in multi-agent setups; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Multi-agent development
- **Detection signals:** Two task briefs name the same files/symbols; conflicting diffs; duplicated implementations.
- **Required inspection:** Maintain an ownership map (task → files); check for intersections before dispatch; inspect merged diff for duplicates.
- **Verification procedure:** Each file has one writer at a time; merged changes show one coherent implementation and no lost hunks.
- **Recommended repair:** Stop one worker, reconcile against both diffs, preserve the better change, re-run verification.
- **Regression prevention:** Partition by disjoint files/modules; use worktrees; serialize shared-file edits.
- **False-positive risks:** Read-only reviewers may read the same files; restrict ownership to writers.
- **Human approval:** Conditional — discarding one agent's work needs review.
- **Related skills:** [`multi-agent-coordination-integrity`](../skills/multi-agent-coordination-integrity/SKILL.md)

### F-AGENT-02

**Incomplete handoff or lost context** — A subagent or next session lacks the requirement, constraints, or findings it needs, so it re-decides or contradicts earlier work.

- **Category:** `multi-agent` (Multi-agent development)
- **Root cause:** Briefs omitted acceptance criteria, constraints, file ownership, or evidence; no durable handoff record.
- **Evidence sources:** `engineering_control`, `agentskills_spec`
- **Frequency evidence:** Common; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / Medium
- **Applicable project types:** Multi-agent or long-running sessions
- **Detection signals:** Worker asks for context already decided; conflicting assumptions; re-implementation of completed work.
- **Required inspection:** Check every brief/handoff includes goal, scope, constraints, file ownership, acceptance criteria, current state, evidence, and open questions.
- **Verification procedure:** Worker's output reflects the stated constraints without asking for already-available facts; next session can resume from the record.
- **Recommended repair:** Rewrite the brief with missing context; reconcile worker output against decisions.
- **Regression prevention:** Standard handoff schema; persist decisions in the repository/state file, not only in chat.
- **False-positive risks:** Exploratory tasks may intentionally invite fresh perspectives; distinguish exploration from implementation.
- **Human approval:** False
- **Related skills:** [`multi-agent-coordination-integrity`](../skills/multi-agent-coordination-integrity/SKILL.md)

### F-AGENT-03

**Unverified subagent claims accepted** — A coordinator reports a worker's result as done without checking the diff, tests, or evidence.

- **Category:** `multi-agent` (Multi-agent development)
- **Root cause:** Trust in natural-language success reports; no independent verification gate.
- **Evidence sources:** `engineering_control`
- **Frequency evidence:** Common orchestration defect; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Multi-agent development
- **Detection signals:** Completion claim cites only "agent X said it succeeded"; no diff/test evidence.; Worker files missing or tests fail when re-run.
- **Required inspection:** Inspect the actual diff, re-run the acceptance test yourself, and compare against the brief.
- **Verification procedure:** Coordinator independently observes diff + passing check output before integrating.
- **Recommended repair:** Reject unverified results; re-run verification; fix or reassign gaps.
- **Regression prevention:** Mandatory evidence return format; coordinator verification checklist.
- **False-positive risks:** Read-only research outputs can be spot-checked by sampling sources instead of redoing all work.
- **Human approval:** False
- **Related skills:** [`multi-agent-coordination-integrity`](../skills/multi-agent-coordination-integrity/SKILL.md), [`ai-engineering-assurance`](../skills/ai-engineering-assurance/SKILL.md)

### F-AGENT-04

**Uncontrolled background processes or environment side effects** — Servers, watchers, containers, or temp files started by agents are left running, hold ports/locks, or mutate the environment unexpectedly.

- **Category:** `multi-agent` (Multi-agent development)
- **Root cause:** No record of launched processes; no cleanup; broad permissions.
- **Evidence sources:** `engineering_control`
- **Frequency evidence:** Common in long agent sessions; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Agentic development environments
- **Detection signals:** Stray dev servers/watchers after task end; deleted or modified files outside the workspace; unexpected git status.
- **Required inspection:** Record PIDs/containers launched; at task end check listeners and processes; verify git status matches pre-task state plus intentional changes.
- **Verification procedure:** No agent-launched process remains running unless requested; workspace contains only intended changes; scratch dirs cleaned.
- **Recommended repair:** Stop/remove background resources; restore unintended changes with approval; report leftovers.
- **Regression prevention:** Launch with explicit session labels, cleanup traps, and minimal permissions; run risky work in isolated worktrees/containers.
- **False-positive risks:** Dev servers intentionally left for the user; ask/annotate them.
- **Human approval:** Conditional — killing user-started processes needs confirmation.
- **Related skills:** [`multi-agent-coordination-integrity`](../skills/multi-agent-coordination-integrity/SKILL.md)

## Skill design and evaluation (`F-SKILL`)

Primary skill: [`skill-evaluation-engineering`](../skills/skill-evaluation-engineering/SKILL.md). Patterns: 4.

| ID | Failure | Severity | Likelihood | Confidence |
| --- | --- | --- | --- | --- |
| [F-SKILL-01](#f-skill-01) | Vague, unverifiable skill instruction | Medium | High | High |
| [F-SKILL-02](#f-skill-02) | Duplicate or conflicting skill procedure | Medium | Medium | Medium |
| [F-SKILL-03](#f-skill-03) | Incorrect or over-broad activation trigger | Medium | Medium | Medium |
| [F-SKILL-04](#f-skill-04) | Unmeasured or regressive skill change | High | Medium | High |

### F-SKILL-01

**Vague, unverifiable skill instruction** — A skill says to "review carefully" or "ensure quality" without observable steps, evidence requirements, or a pass/fail condition.

- **Category:** `skill-quality` (Skill design and evaluation)
- **Root cause:** Instructions were written as aspirations rather than procedures; no behavioural test drove the wording.
- **Evidence sources:** `agentskills_spec`, `engineering_control`
- **Frequency evidence:** Common in community skill catalogs; not quantified here.
- **Severity / likelihood / confidence:** Medium / High / High
- **Applicable project types:** Agent skills, prompts, and checklists
- **Detection signals:** Imperative verbs without an object/command/evidence ("be thorough", "check everything").; No required output contract or acceptance condition.
- **Required inspection:** For each instruction ask: what command or observation demonstrates compliance? If none exists, rewrite or delete it.
- **Verification procedure:** A reviewer can determine from the skill text alone what to do, what evidence to collect, and when the task is complete.
- **Recommended repair:** Rewrite instructions with concrete actions, evidence, and completion criteria; add an example output.
- **Regression prevention:** Author skills with a test scenario and run it before publishing.
- **False-positive risks:** High-level principles can be legitimate framing when paired with concrete procedures; judge the whole skill.
- **Human approval:** False
- **Related skills:** [`skill-evaluation-engineering`](../skills/skill-evaluation-engineering/SKILL.md)

### F-SKILL-02

**Duplicate or conflicting skill procedure** — Two skills prescribe different evidence standards or overlapping procedures, so behaviour depends on which skill happened to load.

- **Category:** `skill-quality` (Skill design and evaluation)
- **Root cause:** Skill collection grew without a responsibility map or conflict review.
- **Evidence sources:** `engineering_control`
- **Frequency evidence:** Common as skill collections scale; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Skill ecosystems
- **Detection signals:** Two skills claim the same trigger and give different completion criteria.; The same procedure is duplicated with drifted wording.
- **Required inspection:** List triggers and responsibilities per skill; run overlapping trigger prompts and compare required outputs.
- **Verification procedure:** Each responsibility has one owner skill; shared rules are referenced from one place or stated identically where duplication is intentional.
- **Recommended repair:** Merge duplicates, narrow triggers, and make the orchestrator route to one primary skill per task.
- **Regression prevention:** Maintain a failure-to-skill and trigger map; review overlap on every new skill.
- **False-positive risks:** Complementary skills (orchestrator vs specialist) legitimately overlap in scope; check whether ownership is clear.
- **Human approval:** False
- **Related skills:** [`skill-evaluation-engineering`](../skills/skill-evaluation-engineering/SKILL.md), [`ai-engineering-assurance`](../skills/ai-engineering-assurance/SKILL.md)

### F-SKILL-03

**Incorrect or over-broad activation trigger** — The skill's description causes it to load for irrelevant tasks or never load for the tasks it was written for.

- **Category:** `skill-quality` (Skill design and evaluation)
- **Root cause:** Description written as a summary rather than explicit "use when" conditions with keywords; no trigger tests.
- **Evidence sources:** `agentskills_spec`, `engineering_control`
- **Frequency evidence:** Common; not quantified here.
- **Severity / likelihood / confidence:** Medium / Medium / Medium
- **Applicable project types:** Agent skills
- **Detection signals:** Description lacks when-to-use conditions or includes keywords that match unrelated work.; Manual or automated trigger probes fail (should-trigger does not load; should-not-trigger does).
- **Required inspection:** Run a positive/negative trigger set: at least 5 prompts that should activate and 5 that should not; record activation.
- **Verification procedure:** Positive prompts load the skill; negative prompts about adjacent tasks do not; {trigger_results} recorded in evals.
- **Recommended repair:** Rewrite description with task-specific keywords and explicit exclusions; shorten it to stay under the spec limit.
- **Regression prevention:** Trigger tests in the evaluation suite for every skill.
- **False-positive risks:** Agent implementations vary in skill selection; test on the actual supported clients and report platform.
- **Human approval:** False
- **Related skills:** [`skill-evaluation-engineering`](../skills/skill-evaluation-engineering/SKILL.md)

### F-SKILL-04

**Unmeasured or regressive skill change** — A skill is edited based on intuition, degrading prior detection accuracy, raising false positives, or increasing context cost without evidence.

- **Category:** `skill-quality` (Skill design and evaluation)
- **Root cause:** No baseline results, fixed scoring rules, or versioned evaluation before shipping the edit.
- **Evidence sources:** `agentskills_spec`, `engineering_control`
- **Frequency evidence:** Common where skills are edited without evals; not quantified here.
- **Severity / likelihood / confidence:** High / Medium / High
- **Applicable project types:** Skill ecosystems with evals
- **Detection signals:** No before/after run on the same fixtures and model; scoring rules changed after seeing results.
- **Required inspection:** Compare baseline and candidate on identical fixtures, model IDs, prompts, and scoring code; check context size and latency.
- **Verification procedure:** Candidate results recorded against baseline with precision/recall/false-positive/regression metrics, or explicitly labelled untested.
- **Recommended repair:** Revert or revise the change; rerun; document the measured difference in the changelog.
- **Regression prevention:** Freeze scoring before runs; version skills and store results per revision; require a measurable win or documented rationale.
- **False-positive risks:** Small evaluation samples have high variance; do not over-claim improvements from a handful of runs.
- **Human approval:** False
- **Related skills:** [`skill-evaluation-engineering`](../skills/skill-evaluation-engineering/SKILL.md)
