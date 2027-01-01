---
name: skill-evaluation-engineering
description: >-
  Designs, validates, and improves agent skills with trigger tests, seeded-defect fixtures,
  negative controls, fixed scoring, and versioned results. Use when creating or editing a SKILL.md,
  when a skill seems vague, duplicated, conflicting, or over-broad in activation, when adding
  evaluation scenarios, or when comparing a skill revision against a baseline. Not for ordinary
  application code changes.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: skill-quality
---

# Skill Evaluation Engineering

## Purpose

Prevent F-SKILL-01..04: vague unverifiable instructions, duplicated/conflicting procedures,
incorrect activation triggers, and unmeasured/regressive skill changes. Also generates and scores
the project's evaluation fixtures.

## Scope

Covers authoring/editing skills, trigger quality, duplication/conflict control, fixture and scoring design, and versioned evaluation of skill changes.

## Activation conditions

- Authoring or editing any `SKILL.md`, skill description, or trigger wording.
- Adding/changing evaluation scenarios, fixtures, scoring rules, or baselines.
- A skill's behaviour is suspected to overlap another or to fire on irrelevant tasks.
- Reviewing a skill PR.

## Required evidence

- `scripts/validate-skills.py` output (frontmatter, name/dir match, description limits, required
  sections, forbidden model-specific syntax).
- Trigger probe results: ≥5 should-trigger and ≥5 should-not-trigger prompts with observed
  activation behaviour on at least one client, or a documented structural check when activation
  cannot be tested.
- For behavioural changes: baseline vs candidate on identical fixtures, prompts, model ID, and
  scoring code, with per-defect detection, precision/recall, false positives on negative controls,
  repair success, and regression indicators.
- Version/changelog entry with rationale and recorded results file.

## Procedure

1. **Define responsibility and trigger.** State the one responsibility, its failure IDs, and
   explicit "use when / do not use when" conditions. Check the trigger map for collisions with
   existing skills (read `research/FAILURE_TO_SKILL_MAPPING.md` if present).
2. **Test vagueness.** For every instruction ask: what action, command, evidence, or pass/fail
   condition demonstrates it? Rewrite or delete unobservable verbs ("be careful", "ensure quality")
   unless paired with a concrete check.
3. **Validate format.** Run `python3 scripts/validate-skills.py`. Fix frontmatter errors (name =
   directory, lowercase/hyphens, description ≤1024 chars, metadata strings only).
4. **Trigger tests.** Prepare prompts that should activate the skill and near-miss prompts that
   should not (e.g., "explain what a database index is" should not trigger
   `data-integrity-and-migration-safety`; "write a migration that drops a column" should). Run on
   available clients; record which prompts loaded the skill. If the client cannot report activation,
   record structural trigger review as the limitation.
5. **Behavioural evaluation.**
   - Use fixtures with seeded defects (`evals/fixtures/...`), ground truth with file/line/keywords
     per defect, and clean negative-control fixtures that look suspicious but contain no defect.
   - Run baseline (same task prompt without the skill) and candidate (with skill) under identical
     conditions; store raw reports in `evals/results/<version>/`.
   - Score with fixed `evals/scripts/score.py` before looking at results. Never change ground truth
     or thresholds after seeing results; if a defect was missed in ground truth, add it with a new
     version note and rerun both conditions.
   - Compute: detection recall, precision (findings matching seeded defects / all findings), false
     positives on negative controls, severity-weighted recall, repair success (post-run check),
     unnecessary changes (files touched outside seeded areas), and tool/context cost if measurable.
6. **Improve and re-run.** Fix instructions that failed to produce detection or caused false
   positives. Re-run the same fixtures. Only keep a change that improves or does not regress results;
   otherwise revert.
7. **Version and record.** Update skill `metadata.version`, changelog, and results report. State
   sample size and model limitations honestly; do not generalize from one model.

## Scoring definitions (fixed)

- **Recall** = seeded defects matched by a finding / total seeded defects. A match requires the
  ground-truth failure ID, or matching file + overlapping line range + at least one mechanism
  keyword in the finding text.
- **Precision** = matched findings / total confirmed findings. Extra findings not in ground truth
  count against precision (they are either real extra defects recorded during validation or false
  positives).
- **Negative-control false-positive rate** = findings reported on clean fixtures / number of clean
  fixtures.
- **Severity-weighted coverage** = sum(weight of matched defects) / sum(weight of all defects),
  with Critical=4, High=3, Medium=2, Low=1.
- **Repair success** = scenarios where the fixture's verification command passes after the run and
  failed before / applicable seeded scenarios.
- **Regression indicator** = existing scenario checks that fail after the run.

## Detection signals (of a bad skill)

- Instructions with no action/evidence/acceptance condition (F-SKILL-01).
- Two skills claim the same trigger with different completion criteria (F-SKILL-02).
- Description causes irrelevant activation or misses its own task keywords; trigger probes fail
  (F-SKILL-03).
- Skill change with no before/after run, scoring rules altered after results, guaranteed claims from
  a single sample (F-SKILL-04).

## Severity

- **High:** skill change that degrades detection/repair or raises false positives on controls;
  conflicting skill procedures that produce different completion rules.
- **Medium:** vague instructions, over-broad trigger, missing trigger test.
- **Low:** wording inefficiency; context bloat without behavioural effect.

## Repair

- Rewrite instructions with concrete commands, evidence requirements, and completion gates.
- Narrow/merge skills and route via the orchestrator; keep one owner per responsibility.
- Rewrite descriptions with task-specific keywords and exclusions; stay within the 1024-char limit.
- Revert unmeasured regressions; record the failed experiment in the changelog.

## Verification

`scripts/validate-skills.py` passes; trigger probes recorded (or structural limitation stated); baseline vs candidate results computed by the fixed scorer and stored; no regressions.

## Regression prevention

Version results and rerun the fixed evaluation on every skill change; never alter scoring after seeing results; record trigger probes and limitations so regressions are detectable.

## False-positive controls

- Small evaluation samples have high variance; report sample size and don't claim general
  superiority from a few runs.
- A finding not in ground truth may be a real defect the fixture introduced unintentionally — inspect
  before counting it as a false positive, and version the ground truth if confirmed.
- Trigger activation may differ by client; state the tested client and version.
- A skill may be intentionally broad (orchestrator) — judge scope by its routing role.

## Escalation / human approval

Ask before changing scoring definitions, ground truth for already-recorded runs, or deleting
evaluation scenarios. Never tune fixtures specifically to make a skill look better.

## Final report

Validation output, trigger test results (or limitation), baseline vs candidate metrics table,
fixture/model/condition details, changes made, and remaining evaluation gaps.

## References

- Failure IDs: F-SKILL-01..04.
- Source keys: `agentskills_spec`, `agentskills_repo`, `engineering_control`; prior art in
  `research/EXISTING_SKILLS_COMPARISON.md` (MatiDegli evals `must_find`/`must_not_flag`, obra
  `writing-skills`).
