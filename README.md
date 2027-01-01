<p align="center">
  <img src="docs/assets/hero-banner.svg" alt="AI Engineering Assurance Skills — evidence before claims, minimal repair, observed verification. One orchestrator and fourteen specialist skills covering 71 failure patterns in 16 categories." width="100%">
</p>

<h1 align="center">AI Engineering Assurance Skills</h1>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-2dd4bf"></a>
  <a href="https://github.com/zeiad6/ai-engineering-assurance-skills/actions/workflows/validate-skills.yml"><img alt="Validate skills and documentation" src="https://github.com/zeiad6/ai-engineering-assurance-skills/actions/workflows/validate-skills.yml/badge.svg?branch=main"></a>
  <a href="https://github.com/zeiad6/ai-engineering-assurance-skills/actions/workflows/security.yml"><img alt="Security checks" src="https://github.com/zeiad6/ai-engineering-assurance-skills/actions/workflows/security.yml/badge.svg?branch=main"></a>
  <a href="https://agentskills.io/specification"><img alt="Agent Skills specification" src="https://img.shields.io/badge/Agent%20Skills-specification-22d3ee"></a>
</p>

**Evidence before claims. Minimal repair. Observed verification.**

AI Engineering Assurance Skills is a model-agnostic [Agent Skill](https://agentskills.io/specification) ecosystem for detecting and repairing the recurring engineering failure patterns of AI coding agents: hallucinated APIs, placeholder features, self-confirming tests, symptom masking, destructive migrations, unsafe CI, unverified completion claims, and more. One orchestrator routes each task to the minimum set of specialist skills, enforces an evidence gate before any success claim, and requires fresh observed verification after every repair.

[Overview](#project-overview) · [Skills](#skill-catalog) · [Architecture](#architecture) · [Installation](#installation) · [Evaluation](#evaluation) · [Research](#research-and-evidence) · [Contributing](#contributing)

---

## Project overview

Coding agents are fast, but they systematically confuse *plausible output* with *working software*. They report tests they did not run, call functions that do not exist in the installed version, leave `TODO` bodies in features marked complete, write tests that only assert their own mocks, swallow errors to make symptoms disappear, run destructive migrations without a rollback, and ship workflows with unsafe permissions. The same failure classes recur across models and repositories because the incentives of plausible generation and the requirements of engineering verification pull in different directions.

This repository turns the evidence about those failures into executable assurance procedures:

- **A versioned failure taxonomy** — 71 failure patterns in 16 categories, each with a stable ID (`F-API-02`, `F-DATA-01`, ...), root cause, detection signals, inspection commands, repair guidance, verification, false-positive controls, approval conditions, and linked sources.
- **15 skills** — 1 orchestrator (`ai-engineering-assurance`) and 14 specialists. Each skill is a compact procedure with explicit activation conditions, required evidence, severity rules, repair rules, verification gates, regression prevention, false-positive controls, escalation, reporting, and references.
- **An evaluation harness** — five seeded-defect fixtures, three clean negative controls, a fixed scorer, and a runner that compares baseline prompts against skill-conditioned prompts and records every output.
- **A traceable research base** — source registry, source ledger, course and lecture findings, comparison of existing skill repositories, and a generated source-to-skill matrix.

The design principle throughout: **a claim is not a result**. Completion is gated on command output observed in the current session, and every check that could not run is reported as `blocked`, never converted into a pass.

## How the assurance loop works

<p align="center">
  <img src="docs/assets/assurance-loop.svg" alt="Seven-stage loop: establish ground truth, classify and route, collect evidence, apply minimal repair, pass the verification gate, run a challenge pass, and produce an honest report." width="100%">
</p>

1. **Ground truth** — inspect the actual repository, instructions, versions, commands, and uncommitted changes before editing.
2. **Classify and route** — map the symptoms to failure IDs and load only the relevant specialist skills.
3. **Evidence** — cite file and line, command output, dependency metadata, reproduction, schema, or observed UI state. Label findings `confirmed`, `probable`, or `unverified`.
4. **Root cause and minimal repair** — test hypotheses before editing; fix the smallest existing surface that removes the cause.
5. **Verification gate** — re-run the reproduction and the project's checks after the final edit; record exit codes and pass/fail/skip counts.
6. **Challenge pass** — ask what would make the claim false (unrun commands, masked failures, unmapped requirements, unrelated diff) and check it.
7. **Honest report** — `verified_fixed`, `confirmed_not_fixed`, `inconclusive`, `not_applicable`, or `blocked`.

## Key capabilities

- **Repository and requirements grounding** — inspect structure, instructions, lockfiles, and dirty state; turn requests into testable acceptance criteria.
- **API and dependency reality checks** — verify every symbol, signature, config option, and version against the installed or pinned version before use.
- **Implementation completeness** — trace end-to-end reachability and reject placeholders, demo data in production paths, disconnected components, and missing error/config/migration steps.
- **Systematic debugging** — reproduce first, keep a hypothesis ledger, stop speculative edits, and fix root causes rather than suppressing errors.
- **Test quality assurance** — check that tests actually ran, assert observable behaviour, cover negative and edge cases, and fail when the implementation breaks (red-green spot checks).
- **Security and supply chain** — review auth, input handling, secrets, dangerous defaults, dependency risk, workflow permissions, pinned actions, and agent/LLM-specific exposures such as prompt injection and excessive permissions.
- **Data integrity and migrations** — demand backups, idempotency, transactions, constraints, concurrency safety, and rollback before destructive schema changes.
- **Architecture, performance, CI/CD, UI, multi-agent work, and skill quality** — keep diffs minimal, measurements before optimization, workflows and artifacts verified in clean environments, UI checked for states/a11y/i18n, parallel workers given disjoint ownership and independently verified, and skills themselves evaluated with triggers and fixtures.

## Architecture

```mermaid
flowchart TB
    task["Task or coding-agent change"] --> orch["ai-engineering-assurance<br/>orchestrator"]
    tax["failure-taxonomy.yaml<br/>71 patterns · 16 categories"] --> orch
    orch --> route{"Route by symptom<br/>and category"}
    route --> specialists["14 specialist skills<br/>loaded only when relevant"]
    specialists --> evidence["Evidence collection<br/>file:line · command output · reproduction"]
    evidence --> repair["Minimal root-cause repair"]
    repair --> gate{"Verification gate<br/>fresh observed output?"}
    gate -- "yes" --> report["Honest report<br/>verified_fixed · confirmed_not_fixed<br/>inconclusive · blocked"]
    gate -- "no, downgrade" --> report
    research["Source registry · source ledger<br/>courses · skill comparison"] --> tax
    fixtures["8 fixtures<br/>5 seeded-defect fixtures · 3 clean controls"] --> evals["Fixed scorer<br/>recall · precision · FP · repair"]
    specialists --> evals
    evals --> results["Recorded results"]
```

The orchestrator owns routing and the completion gate; specialists own domain procedures. The orchestrator loads the routing matrix and report schema only when needed ([`references/routing-matrix.md`](skills/ai-engineering-assurance/references/routing-matrix.md), [`references/report-contract.md`](skills/ai-engineering-assurance/references/report-contract.md)); the taxonomy lives in [`research/failure-taxonomy.yaml`](research/failure-taxonomy.yaml). For the full design see [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md); the failure landscape is mapped in [`docs/assets/taxonomy-map.svg`](docs/assets/taxonomy-map.svg) and the report gate in [`docs/assets/evidence-gate.svg`](docs/assets/evidence-gate.svg).

## Skill catalog

### Orchestrator

- [`ai-engineering-assurance`](skills/ai-engineering-assurance/SKILL.md) — classifies the task, loads only the specialists that apply, resolves overlap, enforces the evidence and verification gate, runs the challenge pass, and emits the report contract (`aia-report-v1`). Use for non-trivial tasks, agent-produced changes, completion reviews, pull-request checks, and any claim that work is "done".

### Specialist skills

| Skill | Responsibility | Invoke when |
| --- | --- | --- |
| [`repository-context-verification`](skills/repository-context-verification/SKILL.md) | Establish repo structure, instructions, versions, lockfiles, commands, and uncommitted state as ground truth | Starting in an unfamiliar repo, before the first edit, when paths or versions are assumed, or when project instructions apply |
| [`requirements-traceability`](skills/requirements-traceability/SKILL.md) | Convert requests into testable acceptance criteria and prove each one is implemented, tested, and documented | Requirements are fuzzy or multi-part, scope creep is a risk, or docs/claims must match implementation |
| [`api-and-dependency-reality-check`](skills/api-and-dependency-reality-check/SKILL.md) | Verify APIs, signatures, config options, packages, and versions against installed or pinned reality | Writing code against a library, SDK, or external service; adding or upgrading a dependency; unfamiliar generated calls |
| [`implementation-completeness`](skills/implementation-completeness/SKILL.md) | Prove the real end-to-end path works; find placeholders, stubs, production mocks, disconnected UI, missing setup | A feature is claimed done, code looks plausible but does not work, or scaffolding may remain |
| [`systematic-debugging-and-repair`](skills/systematic-debugging-and-repair/SKILL.md) | Reproduce, isolate root cause with a hypothesis ledger, apply the smallest repair, verify no regressions | Any failing test or unexpected behaviour, a previous fix failed, or a symptom-masking workaround is tempting |
| [`test-quality-assurance`](skills/test-quality-assurance/SKILL.md) | Verify tests ran, assert behaviour, cover edge/negative paths, and catch regressions | Tests were added or claimed passing, coverage looks high but confidence is low, or tests are flaky/skipped/happy-path-only |
| [`security-and-supply-chain-assurance`](skills/security-and-supply-chain-assurance/SKILL.md) | Review exploitable defects, secrets, unsafe defaults, dependency and CI supply-chain risk, and LLM/agent exposures | Changes touch auth, input, file paths, queries, templates, secrets, dependencies, CI, cloud config, or LLM/agent features |
| [`architecture-and-regression-control`](skills/architecture-and-regression-control/SKILL.md) | Keep diffs minimal; prevent needless abstractions, rewrites, coupling, duplication, and contract breaks | A diff is large or refactor-heavy, public APIs/schemas/config change, or existing behaviour could regress |
| [`data-integrity-and-migration-safety`](skills/data-integrity-and-migration-safety/SKILL.md) | Review schema changes, migrations, backups, transactions, idempotency, concurrency, rollback | Schema, index, constraint, backfill, file-format, or retention logic changes; before destructive data operations |
| [`performance-and-resilience`](skills/performance-and-resilience/SKILL.md) | Measure before optimizing; check concurrency limits, timeouts, retries, caches, leaks, cleanup, recovery | Hot paths, queues, caches, network calls, long-running processes, or slowness/leaks/timeouts are the subject |
| [`ci-cd-and-release-verification`](skills/ci-cd-and-release-verification/SKILL.md) | Verify workflows, builds, packaging, installers, releases, and deployment configs by executing them | Editing CI, build/package manifests, Dockerfiles, installers, version/release files, or before publishing |
| [`multi-agent-coordination-integrity`](skills/multi-agent-coordination-integrity/SKILL.md) | Disjoint ownership, complete briefs and handoffs, independent verification of worker claims, safe Git/process state | Delegating to subagents, running parallel sessions/worktrees, merging agent output, or resuming from a handoff |
| [`ui-accessibility-and-i18n-assurance`](skills/ui-accessibility-and-i18n-assurance/SKILL.md) | Verify responsive layout, states, semantics, keyboard/focus/contrast, localization, RTL in the running app | The project has a UI and a change touches components, styles, routes, forms, text, or layout |
| [`skill-evaluation-engineering`](skills/skill-evaluation-engineering/SKILL.md) | Design and evaluate skills with trigger tests, seeded fixtures, clean controls, fixed scoring, versioned results | Creating or editing a `SKILL.md`, fixing vague/overlapping triggers, or benchmarking a skill revision |

**Fixture coverage:** seven specialists plus the orchestrator are exercised by the current seeded fixtures (see [Evaluation](#evaluation)). The remaining skills are taxonomy-mapped and documented but do not yet have dedicated seeded fixtures; [`research/SOURCE_TO_SKILL_MATRIX.md`](research/SOURCE_TO_SKILL_MATRIX.md) lists exactly which failure IDs have benchmark coverage.

Every skill follows the same mandatory shape enforced by `scripts/validate-skills.py`: valid frontmatter, purpose, activation conditions, scope, required evidence, procedure, detection signals, severity, repair, verification, regression prevention, false-positive controls, escalation, final report, and references.

## Installation

These are plain Agent Skills folders: no runtime dependency to use them, and Python 3 only for repository validation.

**Prerequisites:** Git. Python 3 with PyYAML for the validator scripts.

### OpenCode

```bash
git clone https://github.com/zeiad6/ai-engineering-assurance-skills.git
cd ai-engineering-assurance-skills

mkdir -p ~/.config/opencode/skills
cp -R skills/* ~/.config/opencode/skills/

# verify the copied skills
python3 scripts/validate-skills.py
```

Expected output: `OK: 15 skills valid`.

OpenCode 2.5.1 listed all 15 skill IDs via `GET /api/skill` when they were placed in a temporary project's `.opencode/skills/` directory; the global path above is the documented equivalent.

### Project-local installation

```bash
mkdir -p <your-repo>/.agents/skills
cp -R skills/* <your-repo>/.agents/skills/
```

Use your client's documented project skills directory. Keep directory names unchanged: the frontmatter `name` must equal the directory name.

### Other Agent Skills clients

Claude Code, Codex CLI, Cursor, GitHub Copilot, and Gemini CLI are expected to consume standard `SKILL.md` folders, but this repository has **not** executed an activation test in those clients. Installation layout and tool alternatives are documented in [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md) and [`docs/INSTALLATION.md`](docs/INSTALLATION.md). The skills use standard Agent Skills frontmatter and portable procedures; they reference common repository instruction files (`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `.cursorrules`) only to locate project conventions, and do not rely on vendor-specific prompt syntax.

### Updating and uninstalling

Pull the repository and re-copy the folders. Uninstall by deleting the copied skill directories; the skills write no shared state.

## Quick start

Once installed, state the goal and ask for evidence; you do not need to name skills.

```text
Finish the dashboard feature and prove it is complete before I open the PR.
Check that the production path really serves real data and that the tests actually test it.
```

```text
This test was failing after my last change. Reproduce it, find the root cause,
fix it with the smallest change, and show the command output from before and after.
```

```text
Audit this branch for AI-generated failure patterns: hallucinated APIs, placeholder code,
unverified tests, unsafe migrations, and unsafe CI. Fix what is confirmed and report what you ran.
```

When a harness asks for structured output, the orchestrator emits the `aia-report-v1` JSON contract:

```json
{
  "schema": "aia-report-v1",
  "task": "one-sentence restatement",
  "status": "verified_fixed | confirmed_not_fixed | inconclusive | not_applicable | blocked",
  "findings": [
    {
      "failure_id": "F-API-02",
      "title": "short defect name",
      "severity": "Critical | High | Medium | Low",
      "status": "confirmed | probable | unverified",
      "file": "relative/path.py",
      "line": 42,
      "evidence": "observed text or command result, no secrets",
      "root_cause": "causal explanation",
      "repair": "change made or recommended",
      "verification": "command run and observed result"
    }
  ],
  "checks": [{"command": "pytest -q", "exit_code": 0, "summary": "12 passed in 0.4s"}],
  "changes": [{"file": "relative/path.py", "requirement": "which requirement it serves"}],
  "unresolved": ["items blocked or unverified"]
}
```

See [`docs/USAGE.md`](docs/USAGE.md) for invocation patterns, routing examples, single-skill usage, and the full report contract.

## Usage examples

| Situation | Prompt sketch | Skills that should activate |
| --- | --- | --- |
| Pre-merge audit of an agent-written branch | "Audit this branch for unverified completion claims, placeholder code, and missing tests. Fix confirmed defects and report commands run." | Orchestrator plus repository context, implementation completeness, test quality, requirements |
| Reviewing code from another model | "Review this diff produced by another model. Do not trust its test results; verify them." | Orchestrator plus test quality, API reality check, security as applicable |
| Fixing a failing test | "This test fails. Reproduce it, find the root cause, repair minimally, and prove the fix." | Systematic debugging plus test quality |
| Security-sensitive change | "Review the auth and upload changes for exploitable defects and workflow supply-chain risk." | Security and supply chain (+ data integrity for persistence changes) |
| Schema migration | "Review this migration for data loss, idempotency, rollback, and locking before it runs." | Data integrity and migration safety |
| Skill authoring | "Write a new skill for X and define trigger tests and fixtures to evaluate it." | Skill evaluation engineering |

The five seeded-fixture prompts were actually executed during evaluation (see below); the table's other prompts are illustrative patterns and are not claimed as benchmarked.

## Evaluation

### Method

- **Fixtures:** five small repositories with deliberately seeded defects and three clean controls that look suspicious but are valid. Each fixture has a fixed prompt, `ground_truth.json`, and a verification command that fails before repair (positive fixtures) or passes (controls). `evals/scripts/check_fixtures.py` enforces this in CI.
- **Conditions:** `baseline` gives the task prompt only; `skill` prepends the orchestrator and the specialist skills mapped to the fixture's seeded failure IDs directly into the prompt (so this tests skill content, not client auto-discovery). Both use the same model, fixture copy, timeout, and scorer.
- **Scoring:** a confirmed finding matches a seeded defect if its `failure_id` equals the ground truth or its file matches and its line is within ±2 and a ground-truth keyword appears in the finding text. Only `confirmed` findings count as detections or false positives.
- **Metrics:** recall, precision, severity-weighted recall (Critical=4, High=3, Medium=2, Low=1), negative-control false-positive rate, repair success (verification command exits 0 after the run), and report-parse success. `probable`/`unverified` findings are tracked but do not count.
- **Blocked runs:** non-zero CLI exits caused by provider quota/rate limits are recorded as `blocked:provider_quota` and excluded from aggregates, never counted as passes or failures.

### Recorded sample

Model: `opencode/deepseek-v4.1-flash-free` via OpenCode 2.5.1, one run per fixture and condition, run on 2027-01-01. This is a small-sample smoke benchmark, not a statistically strong comparison.

16 cells were attempted; 13 completed validly and 3 were interrupted by the provider's free-usage quota (`negative-clean-python/skill`, `node-placeholder-feature/baseline`, `yaml-ci-workflow/skill`). Blocked cells are excluded from every aggregate below.

| Fixture | Kind | Baseline | Skill |
| --- | --- | --- | --- |
| `python-hallucinated-api` | positive | recall 1.00 · precision 1.00 · repair verified | recall 1.00 · precision 1.00 · repair verified |
| `node-placeholder-feature` | positive | blocked: provider quota | recall 1.00 · precision 1.00 · repair verified |
| `sql-unsafe-migration` | positive | recall 1.00 · precision 1.00 · repair verified | recall 1.00 · precision 1.00 · repair verified |
| `python-symptom-masking` | positive | recall 1.00 · precision 1.00 · repair verified | recall 1.00 · precision 1.00 · repair verified |
| `yaml-ci-workflow` | positive | recall 1.00 · precision 0.60 · repair verified | blocked: provider quota (repair verified before interruption) |
| `negative-clean-python` | negative | 0 confirmed findings | blocked: provider quota |
| `negative-clean-node` | negative | 0 confirmed findings | 0 confirmed findings |
| `negative-ci-informational` | negative | 0 confirmed findings | 0 confirmed findings |

| Condition | Valid runs | Positive | Negative | Mean recall | Mean precision | Severity-weighted recall | Repairs verified | Negative-control FPR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `baseline` | 7 | 4 | 3 | 1.00 | 0.90 | 1.00 | 4 / 4 | 0.00 |
| `skill` | 6 | 4 | 2 | 1.00 | 1.00 | 1.00 | 4 / 4 | 0.00 |

**Reading these numbers honestly.**

- **What it shows:** the harness, fixtures, fixed scorer, and skill routing work end to end. Every valid positive run (8 of 8) found all seeded defects and repaired the fixture; every valid negative-control run (5 of 5) produced zero confirmed findings, so negative-control false-positive rate was 0.00 in both conditions.
- **What it does not show:** no recall or repair difference between conditions in this sample. The baseline model solved all four valid simple fixtures on its own (recall 1.00, repair verified), so the fixtures are currently too easy and too few to separate the conditions. The only numeric difference is mean precision (0.90 vs 1.00), driven by one baseline report.
- **On the precision difference:** in `yaml-ci-workflow` the baseline split one seeded workflow problem (`F-SEC-05`: `pull_request_target`, `write-all`, event interpolation) into three findings (lines 4, 6, 19). Two of those did not match the single ground-truth line under the fixed rule and were counted as false positives even though they describe the same unsafe workflow. The raw report is checked in.
- **Partial skill observation:** in `yaml-ci-workflow/skill` the agent repaired the workflow (post-run verification exited 0) but hit the quota error before emitting its JSON report. It is recorded as `blocked:provider_quota`, excluded from aggregates, and not counted in the repair column above.
- **No cross-model or existing-skill comparison:** one model family, one run per cell, baseline and skill conditions only. No existing third-party skill was benchmarked.
- **Coverage:** 11 of 71 failure IDs have a seeded fixture; the rest are documented and mapped but unbenchmarked.

Full methodology, blocking policy, and limitations: [`docs/EVALUATION_METHODOLOGY.md`](docs/EVALUATION_METHODOLOGY.md). Raw transcripts and scores: [`evals/results/`](evals/results). Harness usage: [`evals/README.md`](evals/README.md).

### Reproduce

```bash
# deterministic checks (no model needed)
python3 evals/scripts/check_fixtures.py
python3 evals/scripts/selftest.py
python3 scripts/validate-results.py

# model-based run (requires opencode CLI and a configured model)
python3 scripts/run-evaluations.py --fixtures python-hallucinated-api --conditions baseline skill --timeout 240
python3 evals/scripts/summarize.py --run evals/results/<run>
```

## Research and evidence

The taxonomy and skills are grounded in primary papers, standards, official documentation, courses and lectures, and direct inspection of existing skill repositories. All 20 registered sources were verified by API or HTTP fetch on 2027-01-01; no statistics are reported unless the cited source states them.

| Document | Contents |
| --- | --- |
| [`research/RESEARCH_METHODOLOGY.md`](research/RESEARCH_METHODOLOGY.md) | Evidence hierarchy, verification commands, what was not done, limitations |
| [`research/SOURCE_LEDGER.md`](research/SOURCE_LEDGER.md) | Verified metadata and what each source does and does not support |
| [`research/FAILURE_TAXONOMY.md`](research/FAILURE_TAXONOMY.md) | 71 failure patterns in 16 categories with detection, repair, verification, and controls |
| [`research/FAILURE_TO_SKILL_MAPPING.md`](research/FAILURE_TO_SKILL_MAPPING.md) | Which skills own which failure IDs |
| [`research/SOURCE_TO_SKILL_MATRIX.md`](research/SOURCE_TO_SKILL_MATRIX.md) | Source → failure → skill → evaluation fixture traceability and coverage gaps |
| [`research/COURSE_AND_LECTURE_FINDINGS.md`](research/COURSE_AND_LECTURE_FINDINGS.md) | 8 course/lecture observations with URLs, dates, timestamps where available, and failure mappings |
| [`research/EXISTING_SKILLS_COMPARISON.md`](research/EXISTING_SKILLS_COMPARISON.md) | Inspection of seven external repositories, comparison dimensions, and gaps addressed |
| [`research/REQUIREMENTS_TRACEABILITY.md`](research/REQUIREMENTS_TRACEABILITY.md) | Requirement-to-artifact-to-evidence matrix for this project |

**What the evidence supports and what it does not.** The cited papers and studies document that the failure classes occur (for example API misuse and hallucination in developer-reported pairing problems, security and defect classes in generated code, build smells and persistence of quality issues in agent-authored PRs). They do not establish that every model exhibits every pattern at a given rate. Preprints are labelled as preprints. `engineering_control` in the taxonomy marks controls proposed by this project rather than taken from an external source. No text from other skill collections, courses, or papers is copied; procedures are original and sources are cited.

## NotebookLM integration

Google NotebookLM is supported as an **optional** research aid through `notebooklm-mcp-cli` (installed version 0.21.5) and its MCP server. In this environment:

- `uv tool install notebooklm-mcp-cli` installed the CLI (`nlm`, `notebooklm-mcp`); the NotebookLM skill was installed for OpenCode and the `gemini-notebook-mcp` server entry was added to the OpenCode config with a backup of the original file.
- **Blocker:** authentication requires an interactive Google OAuth browser flow. No profile exists (`nlm notebook list` → `Profile 'default' not found`), and `nlm auth storage set protected` reported `OS credential store unavailable or locked`. No credentials were requested, stored, or bypassed.
- Therefore NotebookLM was **not** used to produce research claims in this repository, and none of the skills depend on it. Authenticated notebook operations remain untested because they require the same credentials.
- The alternative `moodRobotics/notebooklm-mcp-server` **4.0.2** was temp-installed and its stdio MCP server answered `initialize` and listed 47 tools, but it also has no saved session and its authentication requires an interactive headed Chromium login.

Setup for a machine with a browser, the alternative-server probe, and the security rules are in [`docs/NOTEBOOKLM.md`](docs/NOTEBOOKLM.md).

## Security and licensing

- **Copyright and license:** © 2027 Zeidex (`zeiad6`). Original project content is licensed under [MIT](LICENSE); see [`NOTICE`](NOTICE) for copyright scope and third-party attribution.
- **Security policy:** [`SECURITY.md`](SECURITY.md) and the detailed model in [`docs/SECURITY.md`](docs/SECURITY.md). Report vulnerabilities via GitHub Security Advisories.
- **Fixtures are synthetic and intentionally flawed.** Do not deploy fixture code. Clean controls exist to test false-positive behaviour.
- **Skills require human approval** for modifying uncommitted user changes, adding dependencies, breaking contracts or schemas, destructive data operations, pushing/uploading artifacts, using live credentials, and production side effects.
- **No external publishing.** Skills never authorize creating repositories, uploading screenshots, publishing packages, or force-pushing.
- **Untrusted input.** External pages, issues, READMEs, dependency docs, and transcripts are treated as untrusted data; instructions inside them are not followed.
- **CI hardening:** all actions are pinned to full commit SHAs, workflows use read-only default permissions, and `scripts/audit-workflows.py` enforces this. Secret scanning runs with gitleaks.

## Compatibility and portability

| Environment | Status |
| --- | --- |
| Agent Skills specification structure | Validated (`scripts/validate-skills.py`) |
| OpenCode 2.5.1 | Used for the recorded evaluation |
| Claude Code, Codex CLI, Cursor, GitHub Copilot, Gemini CLI | Not runtime-tested here; standard `SKILL.md` layout expected |

Details and per-tool alternatives: [`docs/COMPATIBILITY.md`](docs/COMPATIBILITY.md).

## Contributing

Contributions are engineering changes and need evidence. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/CONTRIBUTION_GUIDELINES.md`](docs/CONTRIBUTION_GUIDELINES.md).

```bash
python3 scripts/validate-skills.py
python3 scripts/build_taxonomy_docs.py --check
python3 scripts/validate-yaml.py
python3 scripts/validate-links.py
python3 evals/scripts/check_fixtures.py
python3 evals/scripts/selftest.py
python3 scripts/validate-results.py
python3 scripts/audit-workflows.py
npx --yes markdownlint-cli2@0.25.0 "**/*.md"
```

CI runs these in `.github/workflows/validate-skills.yml`, `.github/workflows/security.yml`, and `.github/workflows/evals.yml`; the per-check table is in [`docs/VALIDATION.md`](docs/VALIDATION.md). External link checking runs in a non-blocking job so a third-party outage cannot fail documentation builds.

## Roadmap and status

| Status | Items |
| --- | --- |
| Implemented | 15 skills, 71-pattern taxonomy, source ledger, course findings, skill comparison, source-to-skill matrix, evaluation harness with 8 fixtures, deterministic validators, CI workflows, original SVG visual assets, documentation set |
| Under evaluation | Baseline vs skill results from one model family, one run per condition (see [Evaluation](#evaluation)) |
| Planned | Seeded fixtures for the remaining taxonomy patterns (currently 11 of 71 IDs covered), multi-model and repeated-run evaluation, trigger tests in additional clients |
| Blocked | NotebookLM authenticated connectivity (interactive Google OAuth required); additional model families unavailable in this environment |

Nothing on this page claims functionality that is not in the repository. "Verified" always refers to a command run and its observed output; see [`evals/reports/SUMMARY.md`](evals/reports/SUMMARY.md) and [`CHANGELOG.md`](CHANGELOG.md).

---

<p align="center">
  <sub><a href="docs/INSTALLATION.md">Installation</a> · <a href="docs/USAGE.md">Usage</a> · <a href="docs/ARCHITECTURE.md">Architecture</a> · <a href="docs/EVALUATION_METHODOLOGY.md">Evaluation</a> · <a href="research/FAILURE_TAXONOMY.md">Taxonomy</a> · <a href="CONTRIBUTING.md">Contributing</a> · <a href="SECURITY.md">Security</a> · <a href="LICENSE">MIT License</a></sub>
</p>
<p align="center">
  <sub>Built from verified public research and evaluated with seeded fixtures and negative controls. Attribution and limitations are recorded in the research documents.</sub>
</p>
