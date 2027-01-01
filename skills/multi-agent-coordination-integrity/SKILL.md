---
name: multi-agent-coordination-integrity
description: >-
  Coordinates work split across subagents, parallel sessions, or worktrees: disjoint file ownership,
  complete briefs and handoffs, independent verification of worker claims, safe Git/process state,
  and cleanup of side effects. Use when delegating to subagents, running parallel tasks, merging
  agent outputs, resuming from a handoff, or when multiple agents/sessions might edit the same files
  or environment.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: multi-agent
---

# Multi-Agent Coordination Integrity

## Purpose

Prevent F-AGENT-01..04: overlapping concurrent edits, duplicated work, lost context in handoffs,
accepting unverified worker claims, and uncontrolled background processes/environment side effects.
Also enforces honest verification of subagent reports.

## Scope

Covers ownership partitioning, briefs/handoffs, verification of delegated work, integration, and cleanup of shared environment side effects.

## Activation conditions

- Dispatching subagents/parallel workers or using worktrees/background processes.
- Two or more tasks touch the same repository modules.
- Resuming work from a previous session/handoff/checkpoint.
- Integrating a worker's output into the main tree.

## Required evidence

- **Ownership map**: task → worker → files/symbols (write scope), checked for intersections before
  dispatch. Read-only reviewers may overlap.
- **Brief** per worker: goal, scope, constraints/instructions, file ownership, acceptance criteria,
  current repo state, required evidence format, open questions.
- **Worker return**: files changed, evidence (commands + output), decisions, tests executed,
  unresolved issues.
- **Coordinator verification**: independent diff inspection + re-run of acceptance checks before
  integrating.
- **Environment record**: PIDs/ports/containers launched and cleaned; `git status` before/after.

## Procedure

1. **Decide whether to delegate.** Delegate only independent, well-specified work. For overlapping
   edits or tightly coupled changes, serialize or keep in one agent.
2. **Partition by disjoint files.** Create an ownership map. If intersection is unavoidable, assign
   one writer and make others read-only or serialized. Prefer separate worktrees for parallel
   branches; never let two agents run destructive Git commands on the same working tree.
3. **Write complete briefs.** Include all context from the standard handoff schema below. Do not
   rely on the worker sharing your chat history. State explicitly what must not be changed.
4. **Define return evidence.** Require exact commands run, outputs/counts, file list, and
   unresolved items. Do not accept "done" without artifacts.
5. **Verify independently.** On receipt: read the actual diff, check ownership compliance, re-run
   the key command yourself, and compare against the brief's acceptance criteria. Spot-check research
   claims by sampling sources. Reject or fix unverified results. (F-AGENT-03)
6. **Integrate carefully.** Reconcile overlapping semantics, not just text. Look for duplicated
   implementations created by parallel workers (F-AGENT-01). Run the full suite after integration.
7. **Control side effects.** Launch background servers with recorded PIDs and a cleanup plan; use
   isolated ports/dirs; avoid global installs and shared DBs. At task end stop what you started
   (unless intentionally left for the user, stated explicitly), remove scratch files, and verify
   `git status` shows only intended changes. (F-AGENT-04)
8. **Persist decisions.** Write durable context where the next session will find it (issue/PR
   comment, repo file only if requested, workspace checkpoint file with project-root isolation).
   Never mix state across projects.

## Handoff schema

```text
Goal: <one sentence>
Scope / ownership: <files or modules this worker may edit; explicit exclusions>
Constraints: <instruction files, compatibility, security, style, do-not-touch>
Acceptance criteria: <observable checks + commands>
Repo state: <branch, relevant recent commits, dirty files baseline>
Decisions already made: <id -> decision + rationale>
Evidence required back: <diff, command outputs, tests, unresolved>
Open questions: <only genuinely unresolved>
```

## Detection signals

- Same files/symbols in two write scopes; duplicate new symbols in the merged diff (F-AGENT-01).
- Worker re-asks decided questions, contradicts a decision, or reimplements finished work (F-AGENT-02).
- Completion claimed from "agent said it passed" without diff/test evidence; missing files or failing
  tests on re-run (F-AGENT-03).
- Stray servers/watchers/containers, modified files outside workspace, unexpected dirty state
  (F-AGENT-04).

## Severity

- **High:** overlapping writes lose work; unverified worker claim integrated as complete; leaked
  process holds resources or mutates shared environment.
- **Medium:** incomplete brief causes rework; duplicated logic across workers; missing durable
  handoff record.

## Repair

Reassign overlapping write scopes or serialize the work; rewrite incomplete briefs with the handoff schema; re-run verification for unverified worker claims and correct mismatches; integrate without duplicating symbols; stop leaked processes and clean scratch files.

## Verification

Ownership map shows no write overlaps; every worker result re-verified by the coordinator with observed commands; integration tests pass; environment cleanup checked (`git status`, processes/ports).

## Regression prevention

Document ownership boundaries and handoff evidence expectations; add integration checks for merged work; record cleanup status; keep project state isolated per project root.

## False-positive controls

- Read-only reviewers may read the same files concurrently.
- Exploratory tasks may intentionally invite independent perspectives; don't force a single
  assumption set when brainstorming.
- Research agents need sampling verification, not redoing the whole task.
- A dev server left running is acceptable if the user asked for it or it is clearly annotated.

## Escalation / human approval

Ask before killing processes you did not start, discarding a worker's changes, running shared-state
Git operations (`rebase`, branch deletion), or cleaning untracked user files. Never force-push.

## Final report

Ownership map, briefs issued, per-worker return summary, verification evidence re-run by
coordinator, integration tests, process/cleanup status, and unresolved items.

## References

- Failure IDs: F-AGENT-01..04, F-AGENT-03.
- Source keys: `agentskills_spec`, `engineering_control`; competitor prior art in
  `research/EXISTING_SKILLS_COMPARISON.md` (MatiDegli coordinating-agents, obra dispatching-parallel-agents).
