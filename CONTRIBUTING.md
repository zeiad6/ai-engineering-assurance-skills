# Contributing

Thanks for improving the assurance skills. Changes to procedures are engineering changes: they
need evidence and a before/after check.

## Ground rules

1. Follow the [Agent Skills specification](https://agentskills.io/specification): lowercase
   hyphenated `name` equal to the directory name, `description` ≤ 1024 characters, valid YAML
   frontmatter, progressive disclosure.
2. Every skill must keep the required sections: Purpose, Activation conditions, Scope, Required
   evidence, Procedure, Detection signals, Severity, Repair, Verification, Regression prevention,
   False-positive controls, Escalation, Final report, References.
3. No invented facts, statistics, or API behavior. Cite a key from
   `research/source-registry.yaml`, or mark a rule as an `engineering_control`.
4. Do not copy text from other skill collections. Inspect and cite them instead.
5. Keep procedures executable: every instruction should name a command, artifact, or observable
   check, and every finding must cite file/line or command output.

## Workflow

```bash
python3 scripts/validate-skills.py
python3 scripts/validate-links.py
python3 scripts/build_taxonomy_docs.py --check
python3 evals/scripts/score.py --help
# optional real run (requires a configured model):
python3 scripts/run-evaluations.py --fixtures <fixture> --conditions baseline skill
```

When editing a skill's behaviour:

1. Describe the failure ID(s) affected and the expected observable improvement.
2. Run the baseline and candidate conditions on the same fixtures and model.
3. Record raw reports and results under `evals/results/` and update `evals/reports/`.
4. Update `metadata.version` and `CHANGELOG.md`.
5. If the change causes regressions or more false positives on clean controls, revert it and record
   the failed experiment.

## Adding a failure pattern

1. Add the pattern to `research/failure-taxonomy.yaml` with a unique ID, category, sources,
   and mapped skills.
2. Run `python3 scripts/build_taxonomy_docs.py` to regenerate `FAILURE_TAXONOMY.md` and
   `FAILURE_TO_SKILL_MAPPING.md`; commit the generated files.
3. If it maps to a new skill, add the skill directory and update the orchestrator routing table.

## Copyright and licensing of contributions

- The project is © 2027 Zeidex (`zeiad6`) and licensed under MIT; see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
- By submitting a contribution you confirm that you wrote it or otherwise have the right to
  submit it, and you license it under the MIT License.
- You retain copyright in your own contributions. You grant the project owner a perpetual,
  worldwide, royalty-free license to use, modify, and distribute those contributions as part of
  this project under the MIT License.
- Do not contribute third-party code, skill text, course transcripts, images, or other material
  unless its license permits it and the source and license are recorded.
- Sign off your commits with `git commit -s` (Developer Certificate of Origin 1.1,
  <https://developercertificate.org/>) to certify your right to submit the work.

## Pull requests

- Keep PRs scoped to one skill/topic.
- State what you ran and observed (exact commands and outputs).
- Do not include secrets, private screenshots, or third-party content without a compatible license.
