---
name: api-and-dependency-reality-check
description: >-
  Verifies that every used API, function signature, config option, package name, and dependency
  version actually exists in the installed or pinned version, and that external integrations match
  the real contract. Use when writing code against a library, framework, SDK, CLI, or external API;
  when adding or upgrading a dependency; when a package or symbol might be hallucinated, deprecated,
  renamed, or from a different major version; when imports, type checks, or runtime calls fail; or
  when reviewing generated code that contains unfamiliar calls.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: api-dependency
---

# API and Dependency Reality Check

## Purpose

Prevent F-API-01..05, F-REPO-05, and F-INT-02: hallucinated functions/options, wrong signatures,
invented or typosquatted packages, version mismatch, unsafe dependency additions, and integrations
built from remembered API contracts. Every non-trivial API claim must be checked against the
installed version or versioned documentation.

## Scope

Covers API usage, package provenance, version compatibility, lockfiles, deprecations, and external integration contracts in the changed code. Does not audit unrelated dependencies or perform active exploitation.

## Activation conditions

- Code calls a library/framework/SDK API that is not already used identically in the repository.
- A new dependency is proposed or a version constraint/lockfile is changed.
- Error messages indicate missing attributes, imports, type mismatches, or deprecated options.
- An external HTTP/webhook/cloud integration is added or modified.
- Reviewing generated code with unfamiliar imports, options, or "novel" library usage.

## Required evidence

1. The pinned version from manifest/lockfile (or the installed version: `pip show`, `npm ls`,
   `cargo tree -i`, `python -c "import x; print(x.__version__)"`).
2. Declaration evidence from that version: installed package source/stubs (`inspect.signature`,
   `.pyi`, `node_modules/**/types`, `go doc`, `cargo doc`/source), or versioned official docs.
3. A probe that proves the call works: compile/type-check/import+call in the project toolchain.
4. For new dependencies: registry metadata (exact name, publisher, repository, release date),
   license, install scripts, and scanner result.
5. For external services: the provider's versioned documentation for the endpoint/auth/webhook
   signature, and a sandbox/test-credential call where possible.

## Procedure

1. **Pin the version.** Read lockfile/manifest before consulting docs. Never assume "latest".
2. **Verify the symbol.** Find it in the installed package or the docs for that exact version:
   - Python: `python -c "import mod; print(hasattr(mod, 'fn'))"`, `inspect.signature`, read `.pyi`.
   - Node/TS: inspect `node_modules/<pkg>/dist/*.d.ts` or `package.json` `types`; run `tsc --noEmit`.
   - Go/Rust/Java: `go doc`, `cargo doc`, IDE/compiler resolution, dependency source.
   If the symbol is absent or has different parameters/return type/async contract, it is a defect.
3. **Record the signature.** Copy the real declaration (parameter names, order, defaults, return
   type, thrown errors) into your notes and match the new call to it.
4. **Probe it.** Write the smallest executable check (a snippet, existing test, or type check) in the
   project environment and observe success.
5. **Check deprecation/version.** Search the changelog/migration guide for removals/deprecations
   between the project version and the docs you read; run build/tests with warnings on.
6. **Validate new dependencies.**
   - Registry: `npm view <pkg> name version repository.url maintainers time`, `pip index versions
     <pkg>`, `cargo search`, `go list -m -versions`.
   - Suspicion check: name distance to known packages (typosquat), newly created package, unknown
     publisher, `postinstall`/setup scripts, excessive permissions.
   - License compatibility and scanner (`osv-scanner -r .`, `trivy fs .`, `npm audit`, `pip-audit`)
     where available; if unavailable, record `blocked` tool and do manual review.
   - Prefer the standard library or an existing dependency; justify any addition.
7. **External integrations.** Verify base URL, auth header/signature, request/response schema, error
   codes, retry semantics, and webhook verification against provider docs. Test against a sandbox
   with non-production credentials; never print secrets. If no sandbox is available, label untested.
8. **Repair.** Replace hallucinated calls with the real API for the pinned version; correct
   arguments/awaits/returns; or deliberately upgrade with changelog review and full test run.

## Detection signals

- Attribute/import/type-check errors on the changed lines (F-API-01, F-API-02).
- Symbol absent from installed package or versioned docs; option name invented (F-API-01).
- Positional/order confusion, missing `await`, wrong callback shape, wrong return handling (F-API-02).
- Package name not resolvable, misspelled, recently transferred/created, or close to popular name
  (F-API-03).
- Warning/deprecation or documented breaking change between lockfile version and docs (F-API-04).
- Manifest changed without lockfile, floating `latest`/`*`, unreviewed install scripts, license
  conflict, scanner finding (F-API-05).
- Integration code with endpoint/header/schema not matching provider docs (F-INT-02).

## Severity

- **Critical:** unverified/typosquatted/malicious package or credential-leaking integration.
- **High:** hallucinated API in a core path; dependency with known critical vulnerability; version
  incompatibility breaking runtime; auth/signature not verified on webhooks.
- **Medium:** wrong optional argument, deprecated API still working, unpinned dev dependency,
  untested external path behind a mock.

## Repair rules

- Use the exact installed-version API; do not "fix" by upgrading unless the task allows it. If an
  upgrade is needed, read the changelog, update lockfile, and run the full suite; report breaking
  changes.
- For invented packages: replace with the real package or remove the dependency and use stdlib or
  existing code. Never install a similar-sounding package without verifying publisher/repo.
- For integrations: align with provider docs; add a contract test against the real schema/sandbox.
- Keep abstractions only where they isolate the external boundary and are tested.

## Verification

- Type check/compile passes with the project's config; executable probe succeeds.
- Tests exercising the call pass; include at least one test that would fail if the call were
  removed or the argument changed.
- For new dependency: lockfile updated consistently, install from clean environment succeeds,
  license recorded, scanner reports no new high/critical finding or a written rationale.
- For external service: sandbox/integration test passes, or is explicitly reported as `blocked`.

## Regression prevention

Add a test that exercises the corrected call/argument against the pinned version; keep a contract test for integration schemas; verify lockfile/install from clean environment; guard against future version drift with pinned ranges and update checks.

## False-positive controls

- Dynamic attributes, plugins, re-exports, `__getattr__`, lazy imports, and monkey-patching may mean
  a symbol is absent statically but valid at runtime — use the probe, not grep alone.
- Private/internal registries make legitimate packages absent from public indexes; verify against
  the configured index and internal docs.
- Compatibility layers may intentionally target multiple versions; verify the supported matrix.
- Webhook test fixtures may intentionally use dummy signatures; check tests are clearly isolated.

## Escalation / human approval

Ask before: installing an unreviewed package (install scripts execute code), upgrading a dependency
across majors, changing a lockfile when not requested, calling a live external service that costs
money or changes data, or handling real credentials.

## Final report

Pinned versions, symbol/signature evidence, probe outputs, dependency registry/license/scanner
results, integration test status (pass or blocked), and unresolved deprecations.

## References

- Failure IDs: F-API-01..05, F-REPO-05, F-INT-02.
- Source keys: `sweagent`, `pair_programming_study`, `human_vs_ai_code`, `nist_ssdf`, `slsa`,
  `owasp_asvs`, `engineering_control`.
