# Validation

Every check below runs locally with Python 3.10+ and Node.js 22 where noted. CI runs the same
commands in `.github/workflows/validate-skills.yml`, `.github/workflows/security.yml`, and
`.github/workflows/evals.yml`.

## Local validation commands

| Check | Command |
| --- | --- |
| Skill frontmatter, naming, required sections, size cap | `python3 scripts/validate-skills.py` |
| Generated taxonomy, mapping, and matrix are current | `python3 scripts/build_taxonomy_docs.py --check` |
| YAML syntax | `python3 scripts/validate-yaml.py` |
| Markdown relative links, anchors, code fences, JSON blocks, Mermaid syntax | `python3 scripts/validate-links.py` |
| Markdown lint | `npx --yes markdownlint-cli2@0.25.0 "**/*.md"` |
| Fixture ground truth and pre-check behavior | `python3 evals/scripts/check_fixtures.py` |
| Scorer self-test (deterministic) | `python3 evals/scripts/selftest.py` |
| Recorded evaluation results consistency | `python3 scripts/validate-results.py` |
| Workflow pinning and permission audit | `python3 scripts/audit-workflows.py` |
| Secret scan (requires gitleaks) | `gitleaks detect --no-git --source .` |
| Python syntax check | `python -m compileall -q scripts evals/scripts` |

Regenerate taxonomy docs after editing `research/failure-taxonomy.yaml`:

```bash
python3 scripts/build_taxonomy_docs.py
```

## CI workflows

| Workflow | Trigger | What it does |
| --- | --- | --- |
| `validate-skills.yml` | push to `main`, PRs, manual | runs all structural checks above and `markdownlint-cli2`; a separate non-blocking job checks external links with lychee |
| `security.yml` | push to `main`, PRs, manual | gitleaks secret scan, workflow pinning/permission audit, Python compile check, and `pip-audit` on the pinned PyYAML test dependency |
| `evals.yml` | push to `main`, PRs, manual | fixture pre-checks, scorer self-test, recorded-result validation, scorer CLI smoke check |

Model-based evaluations (`scripts/run-evaluations.py`) are **not** run in default CI: public
runners have no authenticated model provider, and the repository does not accept provider secrets
for evaluation. Run them locally or in a controlled environment; see
[`EVALUATION_METHODOLOGY.md`](EVALUATION_METHODOLOGY.md).

## External link policy

External link checking is advisory. A third-party site outage or rate limit is reported in the
non-blocking CI job but does not fail required documentation validation. Local checks validate
relative links, anchors, images, and Mermaid structure deterministically.

## Current validation log

Observed locally on 2027-01-01 before the initial publish (Python 3.14.4, Node v22.22.1):

| Command | Observed result |
| --- | --- |
| `python3 scripts/validate-skills.py` | `OK: 15 skills valid` |
| `python3 scripts/build_taxonomy_docs.py --check` | `Taxonomy docs are up to date.` |
| `python3 scripts/validate-yaml.py` | `OK: 7 YAML files parsed` |
| `python3 scripts/validate-links.py` | `OK: 55 markdown files valid (links, anchors, fences, JSON, mermaid)` |
| `python3 evals/scripts/check_fixtures.py` | `OK: 8 fixture pre-checks valid` |
| `python3 evals/scripts/selftest.py` | `OK: scorer self-test passed for 8 fixtures` |
| `python3 scripts/validate-results.py` | `OK: 16 result records valid across 1 run directories` |
| `python3 scripts/audit-workflows.py` | `OK: 3 workflows audited (pinned actions, permissions present)` |
| `python3 -m compileall -q scripts evals/scripts` | exit 0 |
| `npx --yes markdownlint-cli2@0.25.0 "**/*.md"` | `Summary: 0 issues in 0 files` |
| `gitleaks detect --no-git --source . --redact` | `no leaks found` |
| OpenCode 2.5.1 `GET /api/skill` on a temp project with all 15 skills under `.opencode/skills/` | all 15 IDs listed; 0 missing |
| GitHub Markdown API `POST /markdown` on `README.md` (gfm) | 1 h1, 15 h2, 9 h3, 7 tables, 9 code blocks, 1 Mermaid block rendered |
| Temp-installed `notebooklm-mcp-server@4.0.2` MCP stdio probe | `initialize` OK (protocol `2025-06-18`); `tools/list` returned 47 tools; warning: no session data |
| Temp-installed `notebooklm-mcp-auth` probe | blocked: headed Chromium cannot launch without XServer; interactive Google login unavailable |

Observed GitHub Actions results after pushing:

| Run | Workflow | Commit | Result |
| --- | --- | --- | --- |
| 53095920171 | Validate skills and documentation | `88e79d3` | success |
| 53095920159 | Evaluation harness checks | `88e79d3` | success |
| 53095920147 | Security | `88e79d3` | success |
| 53120593204 | Validate skills and documentation | `b5df0a1` | success |
| 53120593076 | Evaluation harness checks | `b5df0a1` | success |
| 53120593095 | Security | `b5df0a1` | success |
| 53121480606 | Validate skills and documentation | `2a6ea58` | success |
| 53121480598 | Evaluation harness checks | `2a6ea58` | success |
| 53121480617 | Security | `2a6ea58` | success |

The workflow runs carry non-failing annotations that Node.js 20 actions are forced to run on
Node.js 24; no step failed.
