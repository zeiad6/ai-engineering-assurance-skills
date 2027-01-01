---
name: data-integrity-and-migration-safety
description: >-
  Protects persistent data: reviews schema changes and migrations for destructive operations,
  idempotency, transactions, constraints, concurrency, backups, and rollback, and validates them on
  a scratch copy. Use when a change alters database schema, indexes, constraints, data backfills,
  file formats, or retention/deletion logic; when writing or reviewing migrations; when race
  conditions or lost updates may occur; or before any destructive or irreversible data operation.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: data-integrity
---

# Data Integrity and Migration Safety

## Purpose

Prevent F-DATA-01..04, F-IMPL-05, and F-PERF-04: destructive migrations, non-idempotent or partial
operations, missing transactions/constraints, race conditions, broken backups/rollback, unsafe file
writes, and unbounded data access patterns.

## Scope

Covers schema/DDL changes, data backfills, transactions, constraints, concurrency invariants, backups/rollback, and persistent file writes. Never authorizes destructive operations on production data.

## Activation conditions

- Any migration, schema change, index/constraint change, backfill, or data transformation.
- Code changes persistence semantics, transactions, concurrency, deletion/retention, or file writes.
- New tables/columns/config required by a feature.
- A test or service shows inconsistent state under concurrent or failing operations.

## Required evidence

- The exact migration/DDL statements and their order; engine and version (transactional DDL support
  differs).
- A scratch database/copy: run migration forward, run again (idempotency), run rollback/down or
  document why none exists, verify row counts/invariants and application queries before/after.
- Data volume and backup status for any destructive step (or explicit statement that data is
  disposable/empty with evidence).
- Transaction boundaries and query plan/indexes for changed access paths.
- Concurrency test or atomic-update proof where invariants can race.

## Procedure

1. **Classify the change.** Read every statement. Flag destructive ones: `DROP`,
   `TRUNCATE`, `DELETE`, column renames, type narrowing, `NOT NULL` without default on populated
   tables, destructive `ALTER`, unique constraint additions on dirty data. (F-DATA-01)
2. **Do not run destructive migrations on production or shared data.** Use a scratch
   database/file copy. If no scratch environment exists, report `blocked` with the exact missing
   prerequisite; never validate against real data.
3. **Design safe migration (expand-contract).**
   - Add new nullable column/table → deploy code writing both → backfill in resumable batches →
     switch reads → verify → remove old only after a waiting window.
   - Provide idempotent guards: `IF NOT EXISTS`, existence checks in migration framework, or
     migration ledger; repeated runs must be no-ops or safe. (F-DATA-02)
   - For batch backfills: checkpoint/replayable key ranges, throttle, transaction per batch, and
     resumability from interruption. Test interruption on scratch copy.
4. **Transactions and concurrency.** Ensure multi-step writes are atomic or compensatable. Avoid
   read-modify-write without locking or conditional update: use `UPDATE ... WHERE version/balance
   = expected`, unique constraints, `SELECT ... FOR UPDATE`, or serializable/optimistic versioning
   as fitting. Add DB constraints for invariants (unique, FK, check, not-null). Test with two
   concurrent writers; assert final invariant (e.g., no double spend/lost update). (F-DATA-03)
5. **Rollback and backup.** Verify a restore from backup on a copy where feasible; for file writes
   use temp file + fsync + atomic rename; for deletions use dry-run, soft-delete, or retention
   window; document rollback steps. (F-DATA-04)
6. **Access-path sanity.** Check query plans/indexes for new filters/joins; avoid N+1 in
   backfills/loops; bound batch sizes and memory. (F-PERF-04)
7. **Configuration/initialization.** New schema dependencies must have a migration path and startup
   readiness; clean database must initialize and serve the feature. (F-IMPL-05)
8. **Verify on copy.** Run forward migration, re-run, rollback/re-run, app-level queries/tests,
   concurrency test, and invariant counts. Record outputs.

## Detection signals

- Destructive DDL/DML without backup/backfill/rollback plan (F-DATA-01).
- Non-idempotent DDL (`CREATE INDEX` without `IF NOT EXISTS` outside migration framework tracking),
  unconditional inserts, partial state after failure (F-DATA-02).
- Read-modify-write across requests without atomicity, missing unique/FK/check constraints,
  risky default isolation assumption (F-DATA-03).
- No backup step, truncate-in-place for critical files, deletion job without dry-run/retention
  (F-DATA-04).
- Unbounded batch/backfill, N+1 queries in data paths (F-PERF-04).
- Schema usage without migration/init step (F-IMPL-05).

## Severity

- **Critical:** irreversible drop/rewrite of production data, no recovery path, race allowing
  financial/security invariant violation.
- **High:** migration fails midway leaving inconsistent schema/data; non-idempotent migration;
  missing backup before destructive change; missing constraint allowing orphans/duplicates.
- **Medium:** inefficiency in batch backfill; missing dry-run on bounded admin operation;
  documented-but-unverified rollback.

## Repair

Rewrite destructive steps as expand-contract with backfill and verification; add idempotency guards and resumable batches; wrap multi-step writes atomically and add DB constraints/conditional updates; add backup/dry-run/rollback steps. Validate the repaired migration on a scratch copy.

## Verification

Scratch-copy run shows forward migration, idempotent re-run, rollback where supported, row counts/invariants preserved, concurrency test passing, and application tests passing; production data untouched.

## Regression prevention

Add migration tests on scratch DB (forward, repeat, rollback), invariant tests (uniqueness/FK/concurrency), and document backup/rollback steps for operators. Keep destructive changes behind approval.

## False-positive controls

- Empty/dev databases and explicitly approved destructive resets are acceptable when stated.
- Some engines lack transactional DDL; rollback may be a compensating migration — verify it exists.
- Single-writer batch jobs may not need row locks; confirm concurrency model before flagging.
- Ephemeral caches/temp files need not be backed up; classify data first.
- Small tables may not need indexes; measure plan on representative volume.

## Escalation / human approval

**Always require explicit owner approval** before running destructive/irreversible migrations or
deletions, changing production backups, or modifying production data. This skill does not authorize
running anything against real data.

## Final report

Migration statement inventory with destructive classification, scratch-test outputs (forward,
re-run, rollback, invariants), concurrency test result, backup/rollback status, and blocked items.

## References

- Failure IDs: F-DATA-01..04, F-IMPL-05, F-PERF-04.
- Source keys: `nist_ssdf`, `owasp_asvs`, `engineering_control`, `fowler_test_pyramid`.
