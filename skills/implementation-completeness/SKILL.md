---
name: implementation-completeness
description: >-
  Verifies that requested behaviour is actually implemented and reachable end to end: no
  placeholders, stubs, demo/mock data in production paths, unconnected components, or missing
  error, config, and initialization steps. Use when a feature is claimed done, when reviewing
  AI-generated implementations, when UI or API code seems to exist but does not work in the running
  app, when TODO/pass/NotImplemented or sample data may remain, or when setup/config/migration
  prerequisites might be missing.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: implementation-completeness
---

# Implementation Completeness

## Purpose

Prevent F-IMPL-01..05 and F-IMPL-03/04 variants: shipping placeholders, disconnected components,
mock data in production, and unhandled error paths. "Code exists" is not completion; the real path
must execute.

## Scope

Covers reachability, wiring, placeholders, mock/demo data, error and edge handling, and operational prerequisites of a requested feature or fix.

## Activation conditions

- A feature, endpoint, component, command, or integration is reported as complete.
- The diff adds files/functions whose callers or wiring are not obvious.
- The app has UI, persistence, external services, or configuration.
- A previous agent produced scaffolding or generated many files quickly.

## Required evidence

1. The end-to-end call path from entry point to effect (route/registration → handler → service →
   storage/external call → output), each link cited by file:line.
2. A real execution trace through that path: app run/browser click, HTTP request, or CLI invocation
   with real (non-mock) inputs, with observed output/state change.
3. Search results for placeholder patterns and mock imports in non-test code.
4. List of new runtime dependencies (env vars, config keys, DB schema/migrations, permissions) and
   where they are provisioned.
5. Results for the error/edge-case matrix (invalid input, empty, not found, failure, permission
   denied).

## Procedure

1. **Trace the path.** Start at the public boundary. Confirm each newly created symbol is
   referenced and reachable. Unreferenced components/handlers are disconnected unless they are public
   library exports.
2. **Hunt placeholders.** Search changed and adjacent files:
   `rg -n "TODO|FIXME|XXX|NotImplemented|placeholder|dummy|stub" <paths>`;
   look for empty bodies, `return []`/`return null`/`pass`, hardcoded sample arrays, fixed IDs.
3. **Check data sources.** Verify production modules do not import test fakes/mocks/fixtures; verify
   the service uses real configuration and that behaviour changes with input. Confirm any
   intentional offline/demo mode is explicit and documented.
4. **Wire-up check.** For UI: route registered, component rendered, provider installed, handler
   bound, API client called. For backend: route registered, handler delegates to real service,
   persistence writes/reads, response serialized. For CLI: command registered, args parsed, action
   executed.
5. **Operational prerequisites.** List new env vars/keys, migrations, seed/permissions, assets, and
   docs. Confirm each exists in example config, migration files, startup validation, and setup docs.
   Test from a clean state where feasible.
6. **Error and edge behaviour.** Enumerate: missing/invalid input, empty data, not found, timeout,
   unauthorized, downstream failure, duplicate submit. Verify explicit handling (typed error/4xx/UI
   state); ensure errors are not swallowed.
7. **Run the real path.** Execute the smoke test (curl, CLI, browser via available tooling). Capture
   status, output, and side effects.

## Detection signals

- `TODO`, `pass`, `NotImplemented`, empty function body, constant return, placeholder copy in a
  path claimed complete (F-IMPL-01).
- Component/route/handler defined but never imported/registered; feature works only in a story/test
  (F-IMPL-02).
- Mock/fixture/sample imports or inline demo arrays in runtime modules; identical output every run;
  no network/persistence call (F-IMPL-03).
- Only happy-path branches; unchecked input; bare except; missing 404/empty/permission handling
  (F-IMPL-04).
- New env/config/schema usage without example, template, migration, or startup validation
  (F-IMPL-05).

## Severity

- **Critical:** demo/mock data served as production behaviour; data written to the wrong store;
  auth-dependent feature reachable without wiring.
- **High:** placeholder implementation reported complete; unconnected primary feature; missing
  migration/config step that prevents startup or silently breaks the feature.
- **Medium:** incomplete error/empty states for non-destructive paths; missing optional config
  documentation; partial admin UI state.

## Repair rules

- Implement the missing behaviour in the existing module rather than adding new layers.
- Wire components into the real router/provider/service; remove unused scaffolding.
- Replace production mocks with real clients/configuration; keep fakes behind test-only boundaries.
- Add validation/error branches and tests for each real failure mode.
- Add migration/config template/startup validation/docs for operational prerequisites.

## Verification

- An executed end-to-end check (command + observed output/state) proves the feature works with real
  input; not only "server started".
- No placeholder markers or production-mock imports remain on the changed path.
- Clean-state setup works following repository docs (or is reported blocked with the exact missing
  prerequisite).
- Edge-case matrix rows are each covered by a passing test or a documented decision.

## Regression prevention

Add an end-to-end smoke test for the real wired path, edge-case tests, and startup/config validation tests; remove scaffolding once wired; keep demo fixtures test-only.

## False-positive controls

- Abstract methods/base interfaces and feature-flagged code may legitimately raise
  `NotImplementedError`; verify the concrete implementation exists and the branch is intentional.
- Examples/demos/fixtures under `examples/`, `tests/`, `fixtures/` are not defects.
- Server-side frameworks may handle validation at a boundary; confirm the framework config actually
  performs it.
- Managed platforms may inject env vars; verify deployment docs before requiring repo entries.
- Public library components are not "unconnected" just because the library does not use them.

## Escalation / human approval

Ask before pointing an app at live external services/credentials, adding production config or
secrets, or changing deployment/migration behavior with data implications.

## Final report

Call path with file:line, execution evidence, placeholder/mock scan results, prerequisite list with
provisioning status, edge-case matrix results, and any remaining unverified path.

## References

- Failure IDs: F-IMPL-01..05.
- Source keys: `swebench`, `pair_programming_study`, `sweagent`, `ai_builds_we_analyze`,
  `fowler_test_pyramid`, `nist_ssdf`, `engineering_control`.
