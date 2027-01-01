---
name: test-quality-assurance
description: >-
  Evaluates whether tests genuinely verify behaviour, actually ran, cover relevant error and edge
  paths, and would catch regressions; detects mock-only assertions, skipped tests, false pass
  claims, and flaky tests. Use when adding or changing tests, when a task claims tests pass, when
  coverage looks high but confidence is low, when reviewing AI-generated tests, or when tests are
  flaky, skipped, or only test the happy path.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: testing
---

# Test Quality Assurance

## Purpose

Prevent F-TEST-01..05, F-IMPL-03/04, and F-INT-01: missing tests, tests that assert implementation
details or mocks rather than behaviour, missing negative/edge tests, unexecuted or misreported test
runs, and flaky/order-dependent tests.

## Scope

Covers test execution evidence, behavioural assertions, negative/edge coverage, isolation/flakiness, and mutation-style red-green checks.

## Activation conditions

- New or changed production behaviour is in the diff.
- Tests were added/modified, or the agent claims "tests pass".
- Test output shows skipped/xfail/0 collected, or CI test step is suspicious.
- A bug fix must be protected by a regression test.

## Required evidence

1. Exact test command(s) from the repository and fresh output with exit code, collected count, and
   passed/failed/skipped counts.
2. Test-to-behaviour mapping: each changed behaviour → test name and assertion on observable
   output/state.
3. A red-green spot check for critical tests: introduce a deliberate defect (temporarily, not
   committed) or use mutation tooling, confirm a test fails, restore.
4. Edge/negative test inventory compared against risk areas.
5. For flaky suspicion: repeated runs and/or randomized order results.

## Procedure

1. **Run the suite now.** Use the project's canonical command (`pytest`, `npm test`, `go test ./...`,
   `cargo test`, etc.). Capture full counts. Zero collected tests is a failure, not success. Remove
   any `|| true`/`continue-on-error` masking and rerun.
2. **Map behaviours to tests.** For each changed production behaviour, name the test that would fail
   if that behaviour regressed. Missing mapping → F-TEST-01.
3. **Inspect test intent.** Read the assertions. Flag tests that only assert mock calls
   (`assert_called_once`, spies), snapshot everything without meaning, or duplicate implementation
   logic. Prefer assertions on return values, persisted state, HTTP response, UI output, or error
   types. Mocks are acceptable at external boundaries; the logic under test must be real.
4. **Red-green spot check.** Temporarily break a key line (e.g., flip condition/return), run the
   relevant test, confirm failure, restore and confirm pass. If nothing fails, the test is not
   validating behaviour (F-TEST-02). Do the same for the original bug fix: revert only the fix
   mentally/copy to confirm the regression test fails.
5. **Check edge/negative paths.** Against the requirement's risk list, confirm tests or documented
   decisions for: invalid/malformed input, empty results, boundaries (0, 1, max), not found,
   duplicate/idempotency, unauthorized/forbidden, downstream error/timeout, concurrency where
   relevant. Missing high-risk cases → F-TEST-03.
6. **Isolation and flakiness.** Look for real time/network/randomness/shared state/sleep/order
   dependence. Re-run the suspicious tests 3–10× and in random order if supported. Freeze time,
   seed randomness, use per-test fixtures/DB state, replace sleeps with deterministic waits
   (F-TEST-05).
7. **Do not game coverage.** Coverage is a clue, not proof; do not add assertion-free tests or
   rewrite tests to match broken code. Existing tests should pass unmodified unless the requirement
   intentionally changes behaviour with approval.

## Detection signals

- Production change with no new/updated test; requirement has no test (F-TEST-01).
- Assertions only on mock interactions; test passes even when implementation is broken (F-TEST-02).
- All cases are happy-path; no invalid/empty/unauthorized/failure cases (F-TEST-03).
- No command output; "tests pass" without counts; skipped/xfail/`|| true` masking; only a subset ran
  silently (F-TEST-04).
- Different results across runs/order; sleeps; shared globals; real network/time (F-TEST-05).
- Tests mock the exact API that the task was supposed to integrate for real (F-IMPL-03 risk).

## Severity

- **Critical:** claiming tests pass when they were not run or failed; masking failures (F-TEST-04).
- **High:** no tests for new behaviour; mock-only tests on core logic; missing tests on a
  security/data/migration path; regression risk unguarded.
- **Medium:** missing non-critical edge tests; flaky tests in non-critical areas.

## Repair

- Add focused unit tests at the lowest effective level plus an integration test through the real
  wiring for cross-component behaviour.
- Rewrite assertion-on-mock tests to assert observable outcomes; keep mocks at I/O boundaries.
- Add parameterized negative/boundary tests derived from requirements.
- Remove masking flags; fix environment qualification so failures are visible.
- For flaky tests, fix isolation and verify by repeated runs.

## Verification

- Observed test command output with exit code 0 and non-zero tests collected; failures explained.
- Red-green check performed for the key test(s) and described.
- Each requirement/risk row has a test or an explicit, justified `not applicable`.
- No unexplained skips or suppressed failures in the relevant suite.

## Regression prevention

Keep the behaviour-to-test map with the change; add red-green spot checks or mutation checks for critical tests; remove masked/skipped tests and verify isolation by repeated runs.

## False-positive controls

- Framework/ORM/validation library tests may cover boundaries elsewhere; check before flagging.
- Pure orchestration tests can legitimately verify call order; require them to be few and labelled.
- Snapshot tests are valid when the snapshot encodes intended output and changes are reviewed.
- A test suite that is legitimately blocked by missing infrastructure must be reported `blocked`,
  not failed or passed.
- Coverage below 100% is normal; judge high-risk paths, not the global number.

## Escalation / human approval

Ask before installing test frameworks/dependencies, rewriting existing tests broadly, changing CI to
make tests pass, or deleting tests that fail for pre-existing reasons.

## Final report

Command(s) and counts, test-to-behaviour map, red-green evidence, edge-case coverage matrix,
flakiness checks, and remaining gaps (`blocked` if tooling missing).

## References

- Failure IDs: F-TEST-01..05, F-IMPL-03/04, F-INT-01.
- Source keys: `fowler_test_pyramid`, `google_eng_practices`, `swebench_verified`, `engineering_control`;
  Missing Semester 2026 `code-quality` and `debugging-profiling` pages (C-02).
