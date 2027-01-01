---
name: ci-cd-and-release-verification
description: >-
  Verifies build, CI workflows, packaging, installers, releases, and deployment configuration by
  executing the same commands locally, validating workflow syntax, testing artifacts in clean
  environments, and checking version/checksum consistency. Use when editing GitHub Actions or other
  CI, build/packaging manifests, Dockerfiles, installers, release/version files, or deployment
  configs; when CI passes unexpectedly; or before publishing a release or package.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: ci-cd-release
---

# CI/CD and Release Verification

## Purpose

Prevent F-CI-01..04, F-SEC-05, F-IMPL-05, F-INT-03, and F-DOC-03: broken or misleading workflows,
incomplete build/packaging, untested release/install/update paths, silently skipped checks, unpinned
toolchains, and missing deployment/config documentation.

## Scope

Covers workflow files, build/package manifests, installers, release/version consistency, deployment config parity, and release documentation. Repository branch-protection settings remain owner actions.

## Activation conditions

- A workflow file (`.github/workflows/*.yml`), CI config, Dockerfile, build manifest, package
  manifest, installer, or version file is added/changed.
- A release, tag, package, or installer is prepared.
- CI status is used as evidence for completion.
- Build works locally but packaging/install in a clean environment is untested.

## Required evidence

- Workflow YAML parsed and linted (actionlint if available; otherwise Python/Ruby YAML parser) and
  triggers/paths/permissions reviewed line by line.
- Local execution of every command the workflow runs, with same runtime version and lockfile
  install mode; exit codes recorded.
- A clean-environment build + install + smoke run of the produced artifact (temp venv/npm prefix/
  container/temp dir), including contents of the package/artifact.
- Version consistency across all manifests/changelog/tag; checksums/signatures where applicable.
- Deployment/environment config diff vs code config reads (env vars, feature flags, secrets names).
- Release/upgrade/rollback test result or explicit `blocked` (e.g., platform unavailable).

## Procedure

1. **Validate syntax and logic.** Parse YAML; run `actionlint` when installed. Check: valid
   triggers and path filters cover the files changed; required jobs actually run; no
   `continue-on-error: true` or `|| true` on checks unless explicitly informational; no invented
   action names or inputs.
2. **Check security posture.** Default `permissions: contents: read`; no `pull_request_target` with
   untrusted checkout; third-party actions pinned to full commit SHA; no `${{ github.event.* }}` /
   PR title interpolation in `run:` — pass via env var and quote. (F-SEC-05)
3. **Pin toolchain and installs.** CI runtime version matches project file; installs respect the
   lockfile (`npm ci`, `pnpm install --frozen-lockfile`, `uv sync --frozen`, `pip install` with
   hashes/constraints, `cargo --locked`). Reject silent floating versions unless policy allows.
   (F-CI-04)
4. **Run the commands locally.** Execute the exact test/lint/build commands with the same
   environment. A CI check that cannot run locally must be explained and labelled `blocked` /
   unverified. Simulate failure (temporarily break a test locally or use a copy) to confirm the
   check would block, when possible.
5. **Build and package.** Build the artifact from a clean tree. Inspect contents for missing
   modules/assets/entry points/metadata; install/run it in a clean temporary environment outside
   the source tree. Fix manifest/build config and add a clean-install check. (F-CI-02)
6. **Release consistency and installers.** Verify version numbers match across files; confirm
   artifact checksums/signing/update verification where the project supports it. Run installer or
   upgrade path in a scratch environment; test upgrade from previous version and rollback if
   applicable. (F-CI-03)
7. **Deployment/config parity.** Cross-check new env vars/config keys against `.env.example`,
   validation schema, deployment manifests, and docs. Add startup validation for required config.
   (F-IMPL-05, F-INT-03)
8. **Documentation.** Ensure setup/release/migration/rollback instructions were updated to match.
   (F-DOC-03)

## Detection signals

- Invalid YAML, wrong event/paths, check suppressed, required job non-blocking (F-CI-01).
- Manifest excludes new files/entry points/deps; artifact fails in clean env (F-CI-02).
- Version mismatch across files, unsigned artifacts, installer not run, updater lacks integrity
  check (F-CI-03).
- Path filter skips changed module; lockfile not used; floating runtime; tests only in one matrix
  entry (F-CI-04).
- Privileged trigger, unpinned action, event-field interpolation (F-SEC-05).
- Config key absent from example/deploy docs (F-INT-03, F-IMPL-05).

## Severity

- **High:** workflow that silently passes broken code/security injection; artifact cannot install
  from clean env; broken installer/updater; release version inconsistency.
- **Medium:** unpinned non-privileged action, path filter that skips some affected files, missing
  release documentation.
- **Low:** informational job formatting, redundant step.

## Repair

Fix workflow triggers, path filters, masking, permissions, and pinning; align runtime/lockfile installs; repair package manifests/assets; reconcile version files and installer integrity; update config/deployment docs. Re-run the affected workflow commands locally after each fix.

## Verification

Workflow YAML parses (and actionlint passes if installed); every workflow command ran locally with exit code recorded; artifact installs and runs in a clean temp environment; version/checksum checks pass; config parity table completed.

## Regression prevention

Keep the local equivalent of CI commands documented; preserve clean-install smoke checks; add version-consistency and config-parity checks to CI; record platform-blocked checks for owner follow-up.

## False-positive controls

- Intentionally non-blocking informational jobs are acceptable if labelled and not presented as
  required checks.
- Branch protection and repo settings cannot be edited from files — report as owner action.
- Monorepo selective CI is valid if dependency graph covers dependents.
- Platform-specific installers (macOS/Windows) cannot be tested on a Linux host — report `blocked`,
  never passed.
- Version pins in lockfile are expected; only flag unpinned *installs* that bypass the lockfile.

## Escalation / human approval

Ask before changing repository/branch-protection settings, publishing releases/tags/packages,
pushing container images, or modifying production deployment config. Do not commit or print
tokens/secrets used by CI.

## Final report

Workflow lint result, local command executions with exit codes, clean-install smoke result,
version/integrity checks, config parity, blocked platform tests, and CI run URL/status if a run was
observed.

## References

- Failure IDs: F-CI-01..04, F-SEC-05, F-IMPL-05, F-INT-03, F-DOC-03.
- Source keys: `nist_ssdf`, `slsa`, `ai_builds_we_analyze`, `agentskills_spec`,
  `engineering_control`.
