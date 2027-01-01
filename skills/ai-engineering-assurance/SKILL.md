---
name: ai-engineering-assurance
description: >-
  Orchestrates evidence-based verification, repair, and completion gating for any coding task.
  Use when starting or finishing a non-trivial software task, when a coding agent may have made
  assumptions for an AI-assisted change, before claiming a task is complete, before opening or
  merging a pull request, when asked to audit or review AI-generated code, or when a change touches
  multiple of requirements, APIs, tests, security, data, CI, performance, accessibility, or
  multi-agent work. Routes to specialized assurance skills without loading them all, demands
  observed evidence, and refuses unverified completion claims.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: orchestration
---

# AI Engineering Assurance (Orchestrator)

## Purpose

Act as the engineering quality coordinator for a task. Establish ground truth, classify failure
risks using the project's failure taxonomy (IDs `F-...`), invoke only the relevant specialized
skills, require evidence before any success claim, and leave a reproducible report.

This skill does not replace domain skills. It decides which ones are needed, prevents duplicate
work, tracks unresolved findings, and blocks unverified completion.

## Scope

Coordinates assurance across a task. Applies to non-trivial code changes, agent-produced work, completion claims, pull requests, and multi-file changes; not to pure questions or one-line edits with no code change.

## Activation conditions

Use when any of these are true:

- Starting or finishing a non-trivial coding task (multiple files, behaviour change, dependency,
  migration, CI change, release).
- The work was produced by a coding agent or another model and needs independent verification.
- The user asks for "audit", "review", "verify", "is this complete", "did the tests run", or
  "fix the bug" in an existing repository.
- A completion message is being prepared and has no fresh command output.
- Multiple workers or sessions are contributing to one change.

Do not invoke for a one-line question with no repository change; answer directly.

## Inputs and required evidence

Before routing, collect (read-only):

1. **Task statement** — quote the user's request verbatim.
2. **Repository state** — `git status --short`, `git diff --stat`, current branch, and any project
   instruction files (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING*`, `.github/copilot-instructions.md`).
3. **Relevant manifests** — language/package manifests and lockfiles, build/test commands.
4. **Existing evidence** — commands already run in this task and their actual output.

Missing inputs are recorded as unknowns; never infer them from memory.

## Routing table

| Trigger or symptom | Load skill | Primary failure IDs |
| --- | --- | --- |
| Any task with an existing repo, unknown stack, or instructions | `repository-context-verification` | F-REPO-*, F-INT-03 |
| Requirements ambiguous, multi-part, or "done" undefined | `requirements-traceability` | F-REQ-01..05, F-DOC-01..03 |
| New/unknown/updated library API, dependency, external service | `api-and-dependency-reality-check` | F-API-01..05, F-INT-02 |
| Feature implementation, stubs, generated UI, "it works locally" | `implementation-completeness` | F-IMPL-01..05 |
| A bug, failing test, or unexpected behaviour | `systematic-debugging-and-repair` | F-DEBUG-01..05 |
| Tests exist, were added/changed, or completeness is claimed | `test-quality-assurance` | F-TEST-01..05 |
| Auth, input, secrets, dependencies, agent/LLM features, CI security | `security-and-supply-chain-assurance` | F-SEC-01..06 |
| Refactor, architecture change, compatibility concerns, big diff | `architecture-and-regression-control` | F-ARCH-01..04, F-REQ-03/05, F-INT-01/04 |
| Schema, migration, transaction, persistent state, backups | `data-integrity-and-migration-safety` | F-DATA-01..04, F-IMPL-05 |
| Hot path, concurrency, timeouts, caches, load, reliability | `performance-and-resilience` | F-PERF-01..04 |
| Workflow, build, packaging, installer, release, versioning | `ci-cd-and-release-verification` | F-CI-01..04, F-SEC-05 |
| Subagents, parallel tasks, worktrees, cross-session handoff | `multi-agent-coordination-integrity` | F-AGENT-01..04 |
| Project has a UI, RTL, i18n, or accessibility requirement | `ui-accessibility-and-i18n-assurance` | F-UI-01..04 |
| Editing/validating skills, prompts, or trigger/eval design | `skill-evaluation-engineering` | F-SKILL-01..04 |

Load only the rows that apply. A typical bug fix needs 2–3 skills: repository context,
debugging, testing (plus security or data if the diff touches those areas). The taxonomy file
(`research/FAILURE_TAXONOMY.md`) is a reference for IDs, not something to load every time.

## Procedure

### Stage 1 — Ground truth

1. Quote the request and list acceptance criteria (or mark them missing).
2. Run and record repository facts: branch, dirty files, manifests, instruction files, canonical
   test/lint/build commands. Delegate detail to `repository-context-verification`.
3. Record baseline check state *before* changes when a diff already exists or when failures might
   pre-exist (`git stash` is not allowed; use a clean copy or `git worktree`).

### Stage 2 — Classify and route

Map the task and observed symptoms to taxonomy IDs and the routing table. Write an explicit
plan of which skills will be loaded and why. Do not load all skills.

### Stage 3 — Evidence collection

For each applicable skill, collect the required evidence: exact files and lines, command output,
dependency metadata, reproduction result, schema, or UI observation. Each finding must be
labelled `confirmed`, `probable`, or `unverified`. Unverified concerns never block completion but
must be reported.

### Stage 4 — Minimal repair

Apply the smallest change that fixes the confirmed root cause while preserving architecture,
compatibility, data, and user changes. Never rewrite unrelated code or add dependencies without
need. Follow project instructions over generic advice.

### Stage 5 — Verification gate

Completion is allowed only when all of the following are observed in this session:

- The reproduction or acceptance check was run after the final edit and its output recorded.
- Relevant tests (full or justified scoped subset) ran; exit code and pass/fail/skip counts are
  known. "No tests collected" is not a pass.
- Type-check, lint, build, or static checks required by the project ran.
- Any security, data-migration, CI, or UI checks required by the routed skills ran or are explicitly
  `blocked`.
- The final diff touches only files that map to the request.

### Stage 6 — Challenge pass

Adversarially review your own result before reporting:

- What would make this claim false? Check that specific condition.
- Which edited files have no test or check exercising them?
- Which requirement criteria have no verification entry?
- Did any command get silently skipped, exit non-zero, or get filtered through `|| true`?
- Would a second engineer see an unrelated change, stub, TODO, or secret in the diff?

If any answer reveals a gap, fix it or downgrade the status.

### Stage 7 — Honest report

Use the report contract in `references/report-contract.md`. Every result is exactly one of:

- `verified_fixed` — change observed to work and checks passed.
- `confirmed_not_fixed` — defect confirmed, repair not applied or not verified.
- `inconclusive` — evidence incomplete.
- `not_applicable` — check does not apply, with reason.
- `blocked` — cannot proceed because a required dependency/environment is unavailable.

## Non-negotiable rules

1. No success claim without fresh command output from this session.
2. Reproduction before repair for bugs; no speculative edits after two failed hypotheses without
   new evidence.
3. Existing uncommitted user changes are preserved unless explicitly approved for modification.
4. No new dependency, destructive migration, secret write, force-push, or production action without
   explicit authorization.
5. Every finding cites a file and line (or a command and its output).
6. If a check cannot be run, say so and use `blocked`; never convert it into "passed".
7. Do not create summary/plan files unless the user asked; keep the report in the response (and the
   harness JSON file when the evaluation prompt asks for it).

## Detection signals

- A completion claim made without fresh command output in this session (F-DOC-02, F-TEST-04).
- An edit made before repository inspection (F-REPO-01) or against an unverified API (F-API-01).
- A changed file with no mapped requirement or test (F-REQ-02, F-TEST-01).
- Repeated symptom patching, broad exception swallowing, or unmeasured optimization (F-DEBUG-01,
  F-PERF-01).
- Unreviewed dependency, workflow permission, destructive migration, or worker claim (F-API-05,
  F-SEC-05, F-DATA-01, F-AGENT-03).

## Severity classification

- **Critical:** false completion claims masking broken builds/tests; live secret exposure; auth
  bypass; destructive data loss; unverified irreversible action.
- **High:** requirement-breaking change; hallucinated core API; missing regression test on core
  behaviour; broken migration or CI; unverified worker integration.
- **Medium:** incomplete edge handling; unverified doc/API claim; unnecessary abstraction or
  dependency; local reliability gap.
- **Low:** cosmetic or documentation inefficiency with no behavioural risk.

## Repair

Apply Stage 4 only after a confirmed root cause: edit the smallest existing module, keep
architecture and public contracts, preserve user changes, and require explicit approval for
dependency additions, destructive data operations, or breaking contracts. Revert speculative
edits that did not improve evidence.

## Verification

Gate completion on observed output from this session: reproduction/acceptance check after the
final edit, relevant tests with collected/passed/failed/skipped counts and exit code, required
static checks, routed-skill checks or explicit `blocked`, and a diff containing only mapped files.
"No tests collected," skipped checks, and `|| true` masking are not passes.

## Regression prevention

Require a regression test for each fixed defect via `test-quality-assurance`, keep existing tests
unmodified unless the requirement authorizes a behaviour change, and record commands/output in the
report so the next session can reproduce the claim.

## False-positive controls

- Do not invent findings on a clean codebase; report no confirmed defects with the checks run.
- Uncertain concerns are labelled `probable` or `unverified`, not used to block completion.
- Skip skills whose trigger does not apply; note `not_applicable` with a reason.
- Distinguish pre-existing failures from new ones using a baseline run.

## Escalation / human approval

Ask before modifying uncommitted user work, adding dependencies, breaking public contracts or
schema, running destructive data operations, pushing to remotes or publishing artifacts, using
live credentials/services, or performing actions with production side effects.

## Final report

Provide:

- **Status** (one of the five statuses) and the request in one sentence.
- **Verification commands** with exit codes and result counts.
- **Findings** table: ID, severity, status, evidence (file:line or output), action taken.
- **Changes** list mapped to requirements.
- **Unresolved / blocked / unverified** items.
- **Confidence** with reason.

## References

- `references/report-contract.md` — machine-scorable report format.
- `references/findings.json` schema is embedded in the report contract.
- Repository failure taxonomy: `research/FAILURE_TAXONOMY.md` (installed copy may live elsewhere;
  use the IDs regardless of file availability).
