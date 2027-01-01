---
name: systematic-debugging-and-repair
description: >-
  Reproduces a bug or failing test, identifies the root cause with evidence, applies the smallest
  repair, and verifies it without regressions. Use when any test fails, when behaviour is
  unexpected, when fixing a defect or error message, when a previous fix did not work, when the
  original symptom disappears but new failures appear, or when tempted to add retries, broad
  exception handlers, or symptom masks.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: debugging
---

# Systematic Debugging and Repair

## Purpose

Prevent F-DEBUG-01..05: fixing symptoms, skipping reproduction, speculative edit loops, suppressing
errors, and introducing regressions. Completion requires a pre-fix reproduction and a post-fix
observed result.

## Scope

Covers reproduction, root-cause isolation, minimal repair, regression protection, and removal of temporary instrumentation for defects and failing tests.

## Activation conditions

- Any failing test, unhandled error, crash, wrong output, or intermittent defect.
- A repair attempt has already been made without success (enter the ledger loop).
- A user reports "still broken" or tests fail after a change.

## Required evidence

1. **Reproduction record** — exact command/input, observed output/exit code, minimal case, and
   whether it fails deterministically before the fix.
2. **Error text** — full stack trace/log lines read (not skimmed), with file:line.
3. **Causal chain** — input → code path → wrong state → symptom, with evidence at the boundary
   (log breakpoint, print, test, query result).
4. **Hypothesis ledger** — hypothesis, prediction, test, result for each attempt.
5. **Post-fix proof** — reproduction passes; adjacent/full relevant tests pass; output recorded.

## Procedure

1. **Reproduce first.** Run the smallest failing scenario. Record command and output. If it only
   reproduces intermittently, loop it or capture logs; use record/replay or deterministic seeds
   where available. If unreproducible, gather environment/log evidence and mark `inconclusive`
   instead of guessing.
2. **Read the error fully.** Identify the first frame in project code, the actual value vs expected
   value, and any recent changes (`git diff`, `git log -n 5`). Check environment/version.
3. **Localize.** Bisect the path: binary search inputs, disable components, add temporary probes at
   boundaries, inspect state at the failing line. Change one variable at a time.
4. **State a falsifiable hypothesis.** "X causes Y because Z; if I change X, the reproduction should
   produce Y'." Test X in isolation.
5. **Limit blind attempts.** Keep a ledger. After two unsuccessful edits with no new evidence, stop,
   revert your unhelpful edits, add instrumentation, and form a new hypothesis. Never change
   unrelated components to "see what happens".
6. **Repair minimally.** Fix the causal defect at the correct layer. Do not add broad
   `except Exception: pass`, `catch {}`, `2>/dev/null`, retries, timeouts, or input clamping unless
   the root cause is genuinely an external failure and the handling is scoped, logged, and tested.
7. **Guard regressions.** Add/adjust a regression test that fails without the fix. Apply
   characterization tests before touching shared helpers. Run adjacent tests and the full relevant
   suite; compare against baseline for pre-existing failures.
8. **Remove temporary instrumentation** (prints, debug endpoints, modified timeouts) unless
   intentionally kept as real observability.
9. **Verify.** Re-run the reproduction and full relevant suite; record command, exit code, counts.

## Detection signals

- Diff adds catch-all exception handling, retries without backoff, `|| true`, suppressed lint, or
  a null check that hides the cause (F-DEBUG-01, F-DEBUG-04).
- No failing reproduction exists before the change; hypothesis not stated (F-DEBUG-02).
- Multiple speculative edits with no new evidence; diff grows while symptom persists (F-DEBUG-03).
- Original reproduction passes but existing tests/unrelated callers now fail (F-DEBUG-05).

## Severity

- **Critical:** error suppression hides data loss/security failure; fix silently disables validation.
- **High:** symptom fix on core path; fix without reproduction; regression introduced.
- **Medium:** localized error swallowed; repeated ineffective edits; incomplete root-cause isolation.

## Hypothesis ledger format

```text
Attempt | Hypothesis (falsifiable) | Prediction | Test run | Result | Learned
1       | ...                      | ...        | ...      | ...    | ...
```

## Repair

Fix the causal defect at the correct layer with the smallest change. Do not add broad exception
handling, retries, timeouts, clamping, or `|| true` unless the root cause is a confirmed external
failure and the handling is scoped, logged, tested, and documented. Revert edits made under a
disproved hypothesis and remove temporary instrumentation before finishing.

## Verification

- Reproduction command: FAIL before (captured) → PASS after (captured).
- At least one regression test fails if the fix is reverted.
- Full relevant test suite passes with fresh output; pre-existing failures listed separately with
  baseline evidence.
- No new suppression patterns in the diff.

## Regression prevention

Add a regression test that fails if the fix is reverted; run adjacent and full relevant suites; record pre-existing failures separately from new ones.

## False-positive controls

- Defensive handling can be a valid fix when an external dependency is unreliable; require a
  documented reason, bounded retries with backoff, idempotency, and a failure-path test.
- A flaky failure may be infrastructure-related; capture evidence and classify it rather than
  claiming a code fix.
- Errors may legitimately be logged-and-ignored in best-effort cleanup paths; check scope and
  logging explicitly.

## Escalation / human approval

Ask before changing public contracts to fix a bug, reverting user edits, restarting/killing shared
services, or changing production configuration. If reproduction requires production access or data,
stop and request a safe test harness.

## Final report

Reproduction before/after, root cause statement, hypothesis ledger summary, exact fix, regression
test added, commands with exit codes/results, and any residual risks or blocked checks.

## References

- Failure IDs: F-DEBUG-01..05.
- Source keys: `sweagent`, `pair_programming_study`, `debt_ai_boom`, `engineering_control`;
  Missing Semester Lecture 4 (see `research/COURSE_AND_LECTURE_FINDINGS.md` C-02).
