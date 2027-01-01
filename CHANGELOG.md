# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions use
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- Set the copyright holder in `LICENSE` and new `NOTICE` to Zeidex (`zeiad6`), added author
  metadata to all 15 skills, added `.github/CODEOWNERS`, and documented contribution licensing
  and DCO sign-off in `CONTRIBUTING.md`.

## [1.0.0] — 2027-01-01

### Added

- Orchestrator skill `ai-engineering-assurance` with progressive-disclosure routing,
  verification gate, challenge pass, and machine-scorable report contract.
- 14 specialist skills covering repository context, requirements, API/dependency reality,
  implementation completeness, debugging, test quality, security/supply chain, architecture,
  data/migrations, performance/resilience, CI/release, multi-agent coordination, UI/a11y/i18n,
  and skill evaluation.
- Failure taxonomy with 71 patterns in 16 categories (`research/failure-taxonomy.yaml`) and
  generated documentation.
- Source registry/ledger, course and lecture findings, existing-skills comparison, research
  methodology, and requirements traceability.
- Evaluation harness with five seeded-defect fixtures, three clean negative controls, fixed
  scorer, baseline/skill runner, and recorded results.
- Documentation set, original SVG diagrams, premium README, and validation/CI workflows.
- NotebookLM MCP/CLI setup documentation (connectivity blocked on interactive OAuth in this
  environment; documented honestly).
