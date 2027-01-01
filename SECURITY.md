# Security Policy

## Reporting a vulnerability

This repository contains instructions and evaluation fixtures, not a running service. If you find
a security problem in the repository (for example: a skill instructs unsafe behavior, an evaluation
fixture leaks a real credential, or a CI workflow is vulnerable), report it privately through
GitHub Security Advisories ("Report a vulnerability" on the repository Security tab). Please do not
open a public issue containing secrets or exploit details.

Include: affected file/path, the risk, a reproduction or concrete scenario, and suggested
mitigation. We aim to acknowledge within 7 days.

## Scope and safe-use expectations

- Fixtures use synthetic data and intentionally vulnerable patterns for evaluation only. Do not
  deploy fixture code.
- `data-integrity-and-migration-safety` explicitly forbids running destructive migrations against
  production or shared data.
- `security-and-supply-chain-assurance` requires authorization before active exploitation or
  scanning live targets and requires secret redaction in reports.
- Skills do not authorize the agent to create external repos, upload screenshots, publish
  packages, or push to non-project remotes.
- Never commit credentials. `.env` files and keys are ignored by `.gitignore`.

## Supported versions

The `main` branch receives security fixes. Version history is tracked in `CHANGELOG.md`.
