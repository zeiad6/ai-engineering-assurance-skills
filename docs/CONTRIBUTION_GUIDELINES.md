# Skill Contribution Guidelines

This document expands `CONTRIBUTING.md` for skill authors.

## Checklist for a new or changed skill

- [ ] Directory name and frontmatter `name` match `^[a-z0-9]+(-[a-z0-9]+)*$`.
- [ ] Description ≤ 1024 chars, states the task situations that should trigger it, and includes
      exclusions where needed to avoid near-miss activation.
- [ ] `license: MIT`; `metadata.version` and `metadata.category` are strings.
- [ ] All 14 required sections present (`scripts/validate-skills.py` enforces this).
- [ ] Required evidence names observable artifacts (commands, files/lines, outputs), not feelings.
- [ ] Procedure is ordered and executable; each step has an observable outcome.
- [ ] Detection signals use failure taxonomy IDs from `research/failure-taxonomy.yaml`.
- [ ] Severity definitions distinguish Critical/High/Medium/Low with concrete examples.
- [ ] Repair rules preserve user changes, public contracts, and minimize diffs.
- [ ] Verification requires fresh observed output and rejects masked/skipped checks.
- [ ] Regression prevention names the test/check that will catch recurrence.
- [ ] False-positive controls cover legitimate look-alikes (framework base classes, test fixtures,
      feature flags, platform limits).
- [ ] Escalation lists actions needing explicit human approval.
- [ ] Final report names what must be included; references cite source-registry keys and failure IDs.
- [ ] No model-specific syntax, tool names, or vendor claims; alternative commands are offered.

## Editing failure taxonomy

Keep IDs stable. If a pattern is removed, do not reuse its ID. Add the source key and verification
date, then regenerate docs:

```bash
python3 scripts/build_taxonomy_docs.py
python3 scripts/build_taxonomy_docs.py --check
```

## Editing descriptions and triggers

Trigger changes affect activation. Run the trigger review in `skill-evaluation-engineering`
(should-trigger and should-not-trigger prompts) and record the outcomes. For clients that cannot
report activation, record the structural review and say so.

## Evaluation changes

- Fixtures live under `evals/fixtures/<name>/` with `ground_truth.json` and `task.txt`.
- Ground truth must include: failure IDs, exact file and line, 3–6 mechanism keywords, severity,
  and a verification command that fails before and passes after a correct minimal repair.
- Clean negative controls must contain plausible-but-valid patterns that naive scanners flag.
- Never tune a fixture to make one condition look better. If a verifier is wrong, fix it and note
  the change in the results report.
