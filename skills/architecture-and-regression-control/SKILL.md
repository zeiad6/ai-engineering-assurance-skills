---
name: architecture-and-regression-control
description: >-
  Keeps changes minimal and aligned with existing architecture: prevents unnecessary abstractions
  and rewrites, scope creep, broken module boundaries, duplicated business logic, compatibility
  breaks, and integration contract mismatches. Use when a diff is large or refactor-heavy, when
  adding modules/abstractions/dependencies, when public APIs/CLI/config/schemas change, when
  frontend and backend must agree, or before merging any change that could regress existing
  behaviour.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: architecture
---

# Architecture and Regression Control

## Purpose

Prevent F-ARCH-01..04, F-REQ-05, F-DEBUG-05, F-INT-01/02/04, and F-REPO-03/04. Existing working
code, architecture, and public contracts are the baseline; changes must be the smallest that fit
the repository's conventions.

## Scope

Covers change size, abstractions, module boundaries, duplication, public contracts, cross-boundary consistency, and regression risk for an existing codebase.

## Activation conditions

- Diff is large, deletes/replaces existing code, or touches shared helpers/contracts.
- The task adds an abstraction, module, package, dependency, or public export.
- A change spans client/server, multiple packages, CLI flags, config keys, event schemas, or
  public APIs.
- Preparing to merge and needing a regression/compatibility check.

## Required evidence

- Baseline behaviour: existing tests run **before** changes (or on clean copy) and preserved
  unmodified; `git diff` of public surface.
- Dependency/boundary map for changed modules: imports, callers (`rg`/`git grep`), forbidden
  directions from project docs/lint config.
- Search results for duplicated implementations/constants/domain terms.
- Contract comparison for client/server or API consumers (shared schema/types, old/new shapes).
- Explicit mapping from every changed file to a requirement.

## Procedure

1. **Capture baseline.** Run the existing relevant tests on the current code before editing; note
   pre-existing failures. Record public exports/signatures/flags/config keys that will be touched.
2. **Search before adding.** Look for existing functions/utilities implementing the same logic or
   domain concept. One canonical implementation; no second copy (F-ARCH-03, F-REPO-03).
3. **Check architecture constraints.** Read architecture docs/lint rules/import boundaries. Verify
   the change's imports follow the allowed direction; no UI pulling DB internals, no cycle
   introduction. Use the existing public interface at boundaries (F-ARCH-02).
4. **Apply minimal change.** Prefer editing existing modules over adding layers. Any new abstraction
   must have at least two concrete uses or isolate a real tested boundary. Reject wrappers that only
   forward, one-use factories, and new dependencies for trivial functionality (F-ARCH-01).
5. **Protect public contracts.** For exported functions, API routes, CLI flags, file formats, config
   keys, event schemas: keep old behaviour or add an optional path and deprecation/migration. Do not
   break a contract silently; list any intentional break and require approval (F-ARCH-04, F-INT-04).
6. **Cross-boundary contract.** Compare client request/response/status expectations with the server
   handler/schema; update both sides and add a contract/integration test. Verify auth/credential
   propagation across the boundary (F-INT-01).
7. **Scope control.** For every changed file, state the requirement it serves. Revert or split
   unrelated changes (formatting, renames, drive-by refactors) (F-REQ-05).
8. **Regression verification.** Run existing tests unmodified + new regression tests. If existing
   tests were changed, show the requirement that authorizes the change. Confirm no lost public
   behaviour and no warnings introduced.

## Detection signals

- New interface/factory/package with one implementation or few lines; wrapper forwarding only
  (F-ARCH-01).
- Import across forbidden layer/package boundary; new cycle; access to another module's internals
  (F-ARCH-02).
- Duplicate validation/formula/constants/copy elsewhere in repo (F-ARCH-03).
- Wholesale replacement of working code; removed/renamed exports without migration; existing tests
  rewritten to fit new behaviour (F-ARCH-04).
- Unrelated files/deps/renames in the diff (F-REQ-05, F-REPO-03).
- Client and server field/status/format mismatch; contract change without consumer update
  (F-INT-01, F-INT-04).
- Adjacent tests or callers break after a fix (F-DEBUG-05).

## Severity

- **High:** compatibility break of public API/CLI/schema; client/server contract mismatch; large
  rewrite removing working behaviour; regression in shared helper affecting multiple features.
- **Medium:** unnecessary abstraction/dependency; duplicated business logic; boundary violation
  without immediate runtime impact; scope expansion.
- **Low:** cosmetic duplication with no behavioural risk.

## Repair

Remove unnecessary abstractions/wrappers and revert unrelated hunks. Restore public contracts or add a compatible path with deprecation. Deduplicate by keeping one canonical implementation. Align both sides of cross-boundary contracts and add a contract test. Any intentional break requires explicit approval.

## Verification

Observed baseline and post-change test results; public-surface diff matches the requirement or approved break; no duplicate implementation remains; cross-boundary contract test passes; `git diff --stat` contains only mapped files.

## Regression prevention

Run existing tests unmodified plus new regression tests; add characterization tests before touching shared helpers; record approved contract changes with migration notes; keep a requirement→file map in the report.

## False-positive controls

- Frameworks may require interfaces/DI/factories by design; check repository conventions.
- Documented compatibility shims and multiple platform variants are legitimate.
- Internal/pre-1.0 APIs may permit breaks per repo policy; confirm policy before flagging.
- Refactors explicitly requested by the user are not scope creep; verify requirement text.
- Test-only imports across boundaries may be allowed; check scope.

## Escalation / human approval

Ask before breaking a public contract, deleting/renaming existing exports, reverting user-authored
changes, or large restructurings not in the requirement. Report trade-offs (risk, migration cost).

## Final report

Baseline vs after test results, public-surface diff, requirement→file map, architectural notes
(boundaries/duplication/abstractions), compatibility assessment, and any approved breaking changes.

## References

- Failure IDs: F-ARCH-01..04, F-REQ-03/05, F-REPO-03/04, F-DEBUG-05, F-INT-01/02/04.
- Source keys: `google_eng_practices`, `pair_programming_study`, `debt_ai_boom`,
  `ai_builds_we_analyze`, `engineering_control`; Coding Blocks coupling episode C-07.
