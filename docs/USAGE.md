# Usage

## How activation works

Each skill has frontmatter with a `description` written to trigger on concrete engineering
situations. Agents that implement the Agent Skills specification load the name and description at
startup and the skill body only when relevant. The orchestrator `ai-engineering-assurance` is the
entry point: it classifies the task, routes to specialist skills, and enforces the verification
gate.

## Typical prompts

```text
Finish this feature and prove it is complete before I open the PR.
```

```text
Audit this branch for AI-generated failure patterns: placeholder code, hallucinated APIs,
unverified tests, and unsafe migrations. Fix what is confirmed and report what you ran.
```

```text
A test is failing after my change. Reproduce it, find the root cause, fix it minimally,
and show the commands and results.
```

```text
Review this GitHub Actions workflow for supply-chain risks and broken steps.
```

```text
Write a new skill for X and tell me how you will evaluate its triggers.
```

The best prompts state the goal and ask for evidence; you do not need to name individual skills.
Naming a skill is supported too (for example, "use `test-quality-assurance` on these tests").

## Report contract

The orchestrator emits Markdown in conversation and the following JSON when a harness asks for it
(also in `skills/ai-engineering-assurance/references/report-contract.md`):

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
      "evidence": "observed text or command result (no secrets)",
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

Status rules:

- `verified_fixed`: reproduction/acceptance check passed after the final edit and required checks ran.
- `confirmed_not_fixed`: defect confirmed, repair not applied or not verified.
- `inconclusive`: evidence incomplete.
- `not_applicable`: routed check does not apply, reason given.
- `blocked`: required dependency/environment unavailable.

`probable` and `unverified` findings are reported honestly but never used to claim completion.

## Using a single skill

You can install or invoke specialist skills independently:

| Task | Skill |
| --- | --- |
| Starting in an unfamiliar repo | `repository-context-verification` |
| Requirements are fuzzy or multi-part | `requirements-traceability` |
| New library/SDK/API call | `api-and-dependency-reality-check` |
| Feature "done" but maybe stubbed | `implementation-completeness` |
| Failing test or bug report | `systematic-debugging-and-repair` |
| Tests were added or "pass" claimed | `test-quality-assurance` |
| Auth/input/secrets/dependencies/LLM features | `security-and-supply-chain-assurance` |
| Refactor, large diff, public contract change | `architecture-and-regression-control` |
| Schema/migration/transaction/backup | `data-integrity-and-migration-safety` |
| Hot path, concurrency, timeouts, caching | `performance-and-resilience` |
| Workflow, packaging, installer, release | `ci-cd-and-release-verification` |
| Subagents, worktrees, parallel sessions | `multi-agent-coordination-integrity` |
| UI change, accessibility, RTL/i18n | `ui-accessibility-and-i18n-assurance` |
| Editing skills/triggers/eval design | `skill-evaluation-engineering` |

## Evaluation harness

```bash
python3 scripts/run-evaluations.py \
  --fixtures python-hallucinated-api \
  --conditions baseline skill \
  --model opencode/deepseek-v4.1-flash-free \
  --timeout 240
```

See `evals/README.md` and `docs/EVALUATION_METHODOLOGY.md`.

## Failure IDs

Every finding can use an ID from `research/FAILURE_TAXONOMY.md` (71 patterns). IDs are optional
when a defect is outside the taxonomy; use `LOCAL-<short-name>`. The IDs let reports be compared
and scored across runs.
