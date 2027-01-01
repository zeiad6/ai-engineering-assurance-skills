---
name: performance-and-resilience
description: >-
  Checks runtime performance and operational reliability with measurements: no speculative
  optimizations, bounded concurrency/memory, timeouts and safe retries, query/cache efficiency,
  failure recovery, and resource cleanup. Use when changing hot paths, concurrency, queues, caches,
  network calls, long-running processes, or resource management; when asked to optimize or fix
  slowness/leaks/timeouts; or when reviewing reliability-sensitive generated code.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: performance-resilience
---

# Performance and Resilience

## Purpose

Prevent F-PERF-01..04 and F-DATA-03 race aspects: unmeasured or speculative optimization,
unbounded resource growth, missing timeouts/retries/failure recovery, query/cache/blocking
inefficiencies, deadlocks, and resource cleanup failures.

## Scope

Covers measured performance changes, bounded resource use, timeouts/retries, failure recovery, data-access efficiency, and cleanup in runtime code.

## Activation conditions

- The task mentions performance, latency, memory, throughput, load, timeouts, retries, queues,
  workers, streams, concurrency, or long-running services.
- Diff adds caching, parallelism, background jobs, connection/thread pools, unbounded lists/buffers,
  or a network client call.
- Reviewing service code for reliability.

## Required evidence

- **Baseline and after measurement** on the same workload for any optimization: command, dataset
  size, iterations, median (and variance) of the metric; profile output identifying the bottleneck.
- **Bounds**: explicit max concurrency, queue size, page/limit, cache max size/TTL, buffer cap.
- **External call inventory**: every client call with timeout, retry policy (count, backoff, jitter),
  idempotency, and failure mapping.
- **Failure-injection result**: slow/failing downstream behaviour observed under a bounded timeout;
  no duplicated side effects; state consistent; resource released.
- **Query count/plan** for changed data access paths; cache invalidation test where caching added.
- **Cleanup proof** for listeners/timers/threads/connections on normal and error paths.

## Procedure

1. **Measure before optimizing.** If no profile/benchmark establishes the bottleneck, stop and
   collect one (or revert the speculative optimization). Record exact workload and result.
   (F-PERF-01)
2. **Check unbounded growth.** Search for fan-out over user-sized input (`Promise.all`, gather,
   thread per item), unbounded queues/buffers/caches, intervals/listeners/event handlers, large
   in-memory reads, missing pagination. Test with large/repeated input and observe memory/fds.
   (F-PERF-02)
3. **Harden external calls.** Every network/DB/HTTP call needs a timeout (connect + overall),
   bounded retries only on idempotent operations with exponential backoff + jitter (or circuit
   breaker), idempotency keys for write retries, and a mapped error. Failure-injection test: stub a
   hanging/failing dependency and confirm bounded completion and recovery. (F-PERF-03)
4. **Inspect data access and blocking.** Count queries for the changed path (ORM logs/test hook);
   look for N+1, full scans on large tables, missing indexes on filters/joins, and synchronous
   blocking calls in async handlers. Check cache key includes tenant/user/version and test
   invalidation on update. (F-PERF-04)
5. **Concurrency safety.** Review shared mutable state, locks, lock ordering, transactions, and
   deadlock potential; use bounded pools/backpressure and atomic updates. (F-DATA-03 overlap)
6. **Cleanup and shutdown.** Ensure resources close in `finally`/context managers/shutdown hooks on
   success and failure; no leaked timers/subscriptions.
7. **Apply the smallest fix.** Prefer streaming/pagination, caps, pooling, and targeted indexing to
   large rewrites. Keep behaviour tests passing.
8. **Verify with measurement again.** Same workload: show before/after or state no improvement and
   revert. Run correctness tests and failure tests.

## Detection signals

- Performance diff with no baseline/after numbers or profile (F-PERF-01).
- Cache added without max size/invalidation/tenant key; correctness depends on stale TTL (F-PERF-01,
  F-PERF-04).
- Unbounded `Promise.all`/gather/loop over user input, growing array/map/listener, no cap
  (F-PERF-02).
- Client call without timeout; retry loop without backoff/max; non-idempotent retry; no error
  mapping (F-PERF-03).
- Query inside loop/N+1, missing index on hot filter, blocking call inside async loop
  (F-PERF-04).
- Resource registered without removal; missing close on error (F-PERF-02).

## Severity

- **High:** unbounded fan-out/memory growth on user input; retrying non-idempotent writes;
  unbounded hang on external call; data race on invariants.
- **Medium:** N+1 on plausible data sizes; missing cache invalidation; unmeasured optimization with
  complexity cost; missing timeout on low-risk optional call.
- **Low:** micro-optimization without target; bounded small inefficiency.

## Repair

Revert speculative optimizations; cap fan-out/queues/caches; add timeouts and bounded idempotent retries with backoff; remove N+1/blocking calls or add indexes; fix cache keys/invalidation; close resources on all paths; keep only measured improvements.

## Verification

Before/after measurements on identical workload, failure-injection result, query count/plan, cleanup check, and full relevant tests are observed. Unmeasured claims are labelled unverified.

## Regression prevention

Keep the benchmark/failure-injection workload as a runnable test or documented command; add tests for timeout/retry/idempotency and cleanup; re-measure after future changes to the same path.

## False-positive controls

- Small internal scripts with provably bounded inputs may not need pools/limits.
- In-process/local calls may not require network timeouts; verify the boundary.
- Optimizations that are algorithmically necessary (fixing O(n²) on large n) still deserve a quick
  sanity measurement, not a full benchmark lab — state the bound.
- Don't flag absence of caching; caching adds correctness risk unless needed.
- Load tests only in isolated environments; CI variance affects measurements — report variance.

## Escalation / human approval

Ask before installing load-testing/profiling tools, running stress tests against shared
environments, changing timeouts/retries in production config, or significant rewrites. Never run
load tests against third-party services.

## Final report

Baseline/after measurements with workload and variance, profile finding, bounds added, external
call hardening table, failure-injection results, query counts/plan, cleanup verification, and any
unmeasured claims marked as such.

## References

- Failure IDs: F-PERF-01..04, F-DATA-03.
- Source keys: `google_eng_practices`, `nist_ssdf`, `fowler_test_pyramid`, `engineering_control`;
  Missing Semester C-02 sanitizer note.
