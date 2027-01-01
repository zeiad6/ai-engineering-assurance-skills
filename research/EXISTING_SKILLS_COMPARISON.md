# Existing Agent Skills — Inspection and Comparison

Inspected 2027-01-01 from shallow clones under `/tmp/opencode/research/` and metadata from the GitHub
REST API. Skills were judged on their actual `SKILL.md` text, supporting files, test/eval directories,
and licenses — not on star counts or descriptions alone. All inspected repositories permit reuse under
MIT (or Apache-2.0 for the specification). **No text was copied**; this project's skills are written
from scratch. Where a competitor's mechanism is strong, this comparison says so.

## Repositories inspected

| Repository | What it is | License | Relevant assets inspected |
| --- | --- | --- | --- |
| [MatiDegli/engineering-skills](https://github.com/MatiDegli/engineering-skills) | Small, evidence-oriented engineering skill set with tests and evals | MIT (repo) / CC-BY-4.0 (`LICENSE-CONTENT`, skill content) | `skills/auditing-repositories/SKILL.md`, `skills/coordinating-agents/SKILL.md`, `evals/README.md`, `tests/` (12 files) |
| [obra/superpowers](https://github.com/obra/superpowers) | Workflow super-skill library (planning, TDD, debugging, verification) | MIT | `skills/verification-before-completion/SKILL.md` (120 lines), `skills/systematic-debugging/SKILL.md`, `skills/test-driven-development/SKILL.md` (330 lines), `skills/writing-skills/SKILL.md` (399 lines), `tests/` |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 26 production-workflow skills + agents + commands + setup docs for many clients | MIT | `skills/doubt-driven-development/SKILL.md` (245 lines), `skills/source-driven-development/SKILL.md` (218 lines), `skills/code-review-and-quality/SKILL.md` (403 lines) |
| [agent-skills-hub/agent-skills-hub](https://github.com/agent-skills-hub/agent-skills-hub) | Directory/catalog aggregating 815 `SKILL.md` files | MIT | Catalog structure, `skills_index.json` |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | Skills CLI and install tooling | MIT | Repo layout, CLI package, tests |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | Agent Skills specification and reference material | Apache-2.0 | `docs/specification.mdx` |
| [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) | NotebookLM CLI/MCP server | MIT | README, `docs/AUTHENTICATION.md`, `GETTING_STARTED.md`, `MCP_GUIDE.md` |

## Individual skill assessment

### MatiDegli — `auditing-repositories`

- **Purpose:** audits a repository against evidence-based criteria (structure, quality controls,
  dependencies, tests, CI, security, delivery, operations, architecture, measured performance, agent-assisted
  development) and reports gaps with evidence and priorities.
- **Detection:** pass-based inspection with required citations; status vocabulary
  (`pass`/`partial`/`pending-*`); severity/priority; explicit limitations and coverage sections.
- **Evidence:** strong — report requires file/line citations, and its eval scorer
  (`evals/README.md`) verifies finding rows carry an ID, a file with overlapping line range, and a
  mechanism term. `must_find` and `must_not_flag` lists exist; defects have `id`s, `at`, `terms`, `since`.
- **Repair:** audit-only; does not run a repair-and-verify loop.
- **Verification:** report format includes "Verification" sections for some criteria, but the skill's
  scope is assessment rather than executing fixes and re-running tests.
- **Regression prevention:** limited to recommendations in the report.
- **False positives:** explicit `must_not_flag` controls in evals; "Judgment" section; statuses require
  citations. Strong.
- **Portability:** agent-agnostic Markdown skill following the spec.
- **Evaluation:** has `evals/cases`, `RESULTS.md`, and 12 test files including scenario and validation
  tests. This is the strongest evaluation posture among inspected repositories.
- **Maintenance/license:** active (push 2026-12-20), MIT repo code, CC-BY-4.0 content.
- **Gaps relative to this project:** no runtime behavioural scenarios (defects are mostly static
  criteria in audit reports), no repair-success or regression-rate measurement, no model baseline vs
  skill comparison reported in the inspected README/evals, no per-failure detection/repair procedures
  that an agent executes end-to-end, and its `coordinating-agents` skill covers delegation but not the
  16 failure categories here as separate operational playbooks.
- **What we adopt conceptually:** `must_find`/`must_not_flag` scoring and citation-must-include-location.
  Our harness extends this with executable fixtures and repair verification.

### obra/superpowers — `systematic-debugging`, `verification-before-completion`, `test-driven-development`, `writing-skills`

- **Purpose:** enforces process discipline: find root cause before fixing; never claim success without
  running verification commands; write the failing test first; author skills rigorously.
- **Detection:** behaviour-oriented red flags (e.g., "evidence before claims"); not defect-class detection.
- **Evidence:** strong on command output as the gate; requires confirming output before claims.
- **Repair:** `systematic-debugging` gives a four-phase loop (read error, reproduce, hypothesize/isolate,
  minimal fix).
- **Verification:** explicit gate function; this is the clearest existing "no claim without command
  output" rule.
- **False positives:** low risk because it prescribes a process, not a defect classifier.
- **Evaluation:** has a `tests/` directory; no model-based benchmark of skill behaviour in the files
  inspected.
- **Gaps:** prose-heavy (120–400 lines per skill); does not map failures to project-specific evidence
  (e.g., no dependency/API inspection procedure, no migration safety, no CI verification, no UI/a11y, no
  skill-eval metrics). Root-cause loop is model-agnostic but not tied to concrete tool commands.
- **What we adopt conceptually:** strict completion gate and hypothesis ledger; our versions add
  tool-level inspection commands and explicit false-positive checks.

### addyosmani/agent-skills — `doubt-driven-development`, `source-driven-development`, `code-review-and-quality`

- **Purpose:** adds epistemic checks — fresh-context adversarial review of assumptions, grounding
  decisions in official docs, multi-axis review.
- **Detection:** review checklists; source citation; multi-pass axes.
- **Evidence:** `source-driven-development` requires citing official docs; `code-review` uses a
  multi-axis structure (correctness, readability, architecture, security, performance).
- **Repair:** review-oriented; repair depends on the parent workflow.
- **Verification:** has "Verification" sections; not execution-gated benchmarks.
- **False positives:** multiple review axes risk raising stylistic nitpicks; mitigated by guidance but
  not measured.
- **Evaluation:** large number of skills and client setup guides; no eval results inspected.
- **Gaps:** broad lifecycle coverage (26 skills, 200–400 lines each) but no explicit failure taxonomy,
  no seeded-defect evaluation, no single orchestrator that routes by failure class, no verification of
  fixes against runtime fixtures.
- **What we adopt conceptually:** doubt-driven adversarial pass before completion (implemented as
  orchestrator "challenge pass") and source-cited API verification.

### agent-skills-hub/agent-skills-hub

- **Purpose:** discovery index of 815 skills.
- **Finding:** catalogue includes skills for many domains (3D games, Active Directory attacks, etc.);
  it is a distribution directory, not a focused assurance methodology. Useful as discovery evidence,
  not as a competitor to compare procedure-by-procedure.

### vercel-labs/skills

- **Purpose:** CLI to install Agent Skills into agent environments; docs and tests present.
- **Finding:** installation tooling, not engineering content. README/CLI behavior is relevant to our
  installation docs; we do not depend on this package at runtime.

### agentskills/agentskills specification

- **Purpose:** format contract (frontmatter, name=directory, description limits, progressive disclosure).
- **Finding:** all our skills follow it; validated by `scripts/validate-skills.py`.

## Comparison matrix

Ratings are qualitative from inspected files: ● strong, ◐ partial, ○ absent/not inspected.

| Dimension | MatiDegli auditing | obra systematic-debugging / verification | addyosmani doubt/source/review | AI Engineering Assurance (this repo) |
| --- | --- | --- | --- | --- |
| Purpose clarity | ● repository audit | ● debugging & completion gate | ● epistemic + review | ● 16-category failure taxonomy, 15 skills, orchestrator routing |
| Detection method | ● criteria rows with citations | ◐ red-flag patterns | ◐ review checklists | ● per-failure detection signals + inspection commands |
| Evidence requirement | ● file:line citations | ● command output for claims | ◐ source citations for APIs; mixed | ● file:line/runtime evidence; findings JSON schema used by scorer |
| Repair guidance | ○ report only | ◐ four-phase loop; minimal fix | ◐ review remedies | ● per-failure repair procedure + minimal-change rule |
| Fix verification | ○ | ● required command gate | ◐ verification sections | ● executed test/command evidence required; repair scored in evals |
| Regression prevention | ○ recommendations | ◐ test-first | ◐ review process | ● regression tests/characterization tests required per failure |
| False-positive controls | ● `must_not_flag` + judgment | ◐ process-only, low risk | ◐ guidance only | ● negative controls + false-positive checks per failure + confidence labels |
| Portability | ● spec Markdown | ● spec Markdown | ● spec Markdown + many client configs | ● spec Markdown; no model-specific syntax; tool alternatives given |
| Evaluation | ◐ seeded audit cases, scorer, no model baseline comparison shown | ○ not inspected | ○ not inspected | ● seeded runtime fixtures, negative controls, baseline vs skill harness, repair scoring (results depend on model availability; see `evals/reports/`) |
| Maintenance | ● active | ● active | ● active | new project, CI-validated |
| License | MIT code / CC-BY-4.0 content | MIT | MIT | MIT |

## Why a new ecosystem rather than only improving one skill

- Existing skills each cover one slice (audit, debugging loop, review, API grounding) or a huge
  general lifecycle. None binds a failure taxonomy to *runtime* verification, repair, and negative
  controls in one routing system.
- The failure modes most damaging to agent work — unexecuted test claims, hallucinated APIs,
  placeholders shipped as complete, broken migrations, unsafe CI edits, subagent claims accepted
  without inspection — need explicit evidence commands and a scorer that checks whether an agent
  actually ran/fixed them.
- MatiDegli's eval methodology is good but measures audit finding coverage, not whether the agent
  repaired the code, avoided false positives on clean-but-suspicious code, or avoided regressions.
- This project can interoperate with existing skills: the orchestrator routes to specialist skills
  from any collection if installed, but ships self-contained procedures so the ecosystem works alone.

## Non-goals / what we did not copy

- No text, structure, or wording from these repositories was reused.
- Concepts (evidence gate, root-cause loop, `must_find`/`must_not_flag`) are cited as prior art above;
  implementations here are original.
