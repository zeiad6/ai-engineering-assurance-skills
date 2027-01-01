---
name: requirements-traceability
description: >-
  Converts a request into explicit, testable acceptance criteria and verifies every criterion is
  implemented, verified, and documented, with no unrequested scope. Use when requirements are
  ambiguous, long, multi-part, or expressed as a feature/bug request; when starting a task that must
  be proven complete; when checking for missed requirements or scope creep; when docs, changelog, or
  completion claims must match the implementation.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: requirements
---

# Requirements Traceability

## Purpose

Prevent F-REQ-01..05, F-DOC-01..03, and F-ARCH-04: solving a different problem than requested,
missing acceptance criteria, ignoring dependency requirements, silently expanding scope, breaking
compatibility, and making documentation or completion claims that the code does not support.

## Scope

Covers extraction of verbatim requirements, acceptance criteria, dependency awareness, scope control, doc/code reconciliation, and final requirement reconciliation.

## Activation conditions

- A task has more than one requirement, or the request could be read two ways.
- Before implementing a feature or fixing a bug that has acceptance conditions.
- Before final completion claims, PR descriptions, changelog updates, or README edits.
- When a diff contains files not obviously related to the request.

## Required evidence

- The user's request quoted verbatim (and linked issue/spec if present).
- A criterion table where every row has a verification method that can be executed or observed.
- `git diff --stat` and a file→criterion mapping for every changed file.
- Results of the verification commands for each criterion.

## Procedure

1. **Extract requirements verbatim.** Split the request into atomic requirements (R1, R2, ...).
   Do not paraphrase away constraints ("must not", "only", "keep compatible", versions, limits).
2. **Identify ambiguity.** For each requirement, ask what could differ between two reasonable
   interpretations. If the repository or tests answer it, record the evidence; otherwise ask the
   user one concise question, or record a documented assumption with its impact.
3. **Write acceptance criteria.** Each criterion states an observable outcome: input → expected
   output/state/error. Mark non-goals explicitly (what must *not* change).
4. **Map dependencies.** For each interface/schema/config to change, list upstream and downstream
   consumers (search with `rg`/`git grep`), and add a criterion or note for each affected consumer.
5. **Implement minimal changes.** Every changed file maps to a criterion. Unrelated improvements
   are deferred or listed separately with rationale.
6. **Verify each criterion.** Run the associated test/command; record `PASS`/`FAIL`/`BLOCKED` and
   the actual output. A criterion without executed evidence is `unverified`, not done.
7. **Reconcile docs and claims.** Any Readme/API/usage/changelog text changed by the diff must match
   the code; any documented command/flag touched must be executed or checked against the code.
8. **Final reconciliation.** Re-read the original request line by line and confirm no requirement
   was dropped, renamed, or weakened.

## Criterion record

```text
R1: <literal requirement> -> criterion: <observable check, command> -> status: PASS/FAIL/BLOCKED/UNVERIFIED -> evidence: <command + output summary>
R2: ...
Non-goals / not requested: <list>
Assumptions: <assumption -> source or impact>
```

## Detection signals

- Agent's implementation differs in scope, wording, or behaviour from the request (F-REQ-01).
- No criterion states how completion is observed (F-REQ-02).
- Changed interface without updating its callers/schema/config (F-REQ-03).
- Constants/defaults/behaviour chosen without a source (F-REQ-04).
- Diff includes unrelated renames, dependencies, formatting churn, or features (F-REQ-05,
  F-ARCH-04).
- Docs/commands/flags in changed docs not matching code; completion claims without evidence
  (F-DOC-01, F-DOC-02); missing setup/migration notes for an operational change (F-DOC-03).
- Public exports/signatures/format removed without deprecation (F-ARCH-04).

## Severity

- **Critical:** false completion claim on unverified work (F-DOC-02 combined with untested change).
- **High:** misinterpreted requirement; missing acceptance criteria on a substantial change; missed
  dependent consumer; unsupported breaking change; documentation that would break a user's install.
- **Medium:** scope expansion with bounded risk; missing handoff note; outdated doc line.

## Repair

- Rewrite the criterion table from the verbatim request; list mismatches.
- Revert unrelated hunks (after confirming they are your changes, not pre-existing user work).
- Implement missing or corrected requirements.
- Update docs to match reality, or mark them clearly as unverified/planned; never fabricate
  verification.

## Verification

- Every criterion has a PASS row with a command/output observed in this session, or is reported as
  FAIL/BLOCKED/UNVERIFIED.
- `git diff --stat` matches the file→criterion mapping; no unmapped files remain.
- Existing tests (unmodified) still pass; public contracts preserved or deprecation documented.

## Regression prevention

Keep every acceptance criterion mapped to an executable check or documented manual check; ensure unmodified tests pass; add regression tests for fixed requirements; re-check docs when code changes.

## False-positive controls

- Ambiguity may be legitimately resolved by repository conventions or existing tests — record the
  source instead of flagging the agent.
- Exploratory spikes may intentionally have no fixed acceptance criteria; label them as spikes.
- Formatting-only diffs caused by required tooling (formatter on changed files) are acceptable;
  unrelated mass reformatting is not.

## Escalation / human approval

Ask when requirements conflict, when a public contract or database schema must break, when the
change requires new dependencies, or when reverting user-authored work is considered.

## Final report

Requirement table with status and evidence, non-goals, assumptions, unmapped/unresolved files, and
any documentation changed.

## References

- Failure IDs: F-REQ-01..05, F-DOC-01..03, F-ARCH-04.
- Source keys: `google_eng_practices`, `fowler_test_pyramid`, `nist_ssdf`, `swebench`,
  `engineering_control`.
