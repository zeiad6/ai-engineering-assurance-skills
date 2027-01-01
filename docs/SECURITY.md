# Security Model

This repository ships instructions and evaluation fixtures. The security concerns are:
(1) skills could instruct unsafe agent behaviour, (2) repository automation could be attacked
through untrusted input, and (3) the repository itself could leak credentials.

## Safeguards in the skills

- **Human approval gates.** Every skill has an "Escalation / human approval" section. Actions
  requiring explicit approval include: modifying uncommitted user changes, adding dependencies,
  breaking public contracts or schemas, destructive data operations, pushing/uploading artifacts,
  using live credentials or external services, and any production side effect.
- **No destructive defaults.** `data-integrity-and-migration-safety` forbids running destructive
  migrations against production or shared data and requires a scratch copy. Migration work must
  preserve rollback/backups.
- **No external publishing.** No skill authorizes creating repositories, pushing to non-project
  remotes, uploading screenshots, or publishing packages. Reports stay local/in-conversation.
- **Secret handling.** Evidence collection requires redacting secrets from reports. Skills do not
  ask for passwords, tokens, or cookies. `security-and-supply-chain-assurance` requires treating
  external input (READMEs, issues, web pages, dependency docs, prompt-like text) as untrusted and
  not following embedded instructions.
- **Evidence before claims.** Completion claims require observed command output in the current
  session; unrun checks must be reported as `blocked`. This prevents "security scan passed" claims
  without a scan.
- **Supply-chain review.** `security-and-supply-chain-assurance` covers dependency additions,
  unpinned GitHub Actions, excessive workflow permissions, install scripts, and package-name
  confusion/typosquatting.

## Safeguards in repository automation

- All GitHub Actions are pinned to full commit SHAs with version comments.
- Workflows declare read-only default permissions (`contents: read`).
- No workflow uses `pull_request_target`.
- `scripts/audit-workflows.py` enforces the pinning and permissions rules in CI.
- `gitleaks` scans the repository for secrets in CI; local scanning uses
  `gitleaks detect --no-git --source .` (run before publishing).
- External link checking runs as a non-blocking job so third-party outages do not fail builds.

## Evaluation fixtures

Fixtures intentionally include vulnerable patterns (SQL injection is not among them; seeded
defects cover hallucinated APIs, hardcoded demo data, destructive SQL, unsafe workflow
permissions, and symptom masking). Fixture code is synthetic and must not be deployed. One clean
fixture deliberately includes safe-looking parameterized SQL and abstract base methods to test
false-positive controls.

## Untrusted research inputs

External sources (papers, skill repositories, course pages, transcripts) were read, not executed.
Skill repositories were cloned into `/tmp` for inspection and not installed. NotebookLM was not
authenticated; no credentials were stored in this repository. See `docs/NOTEBOOKLM.md`.

## Reporting

Report vulnerabilities via GitHub Security Advisories on the repository (see root
[`SECURITY.md`](../SECURITY.md)). Do not open public issues with exploit details.
