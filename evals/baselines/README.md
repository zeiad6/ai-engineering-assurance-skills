# Baselines

The baseline condition in this harness is the same task prompt, fixture, model, timeout, and
scorer as the skill condition, with no skill text prepended. It measures what the model does on
its own before the assurance skills are available.

Recorded raw transcripts and results live under [`../results/<run>/`](../results) with the
directory naming `<fixture>/<condition>/`. The evaluation report summarizing the recorded run is
[`../reports/SUMMARY.md`](../reports/SUMMARY.md).

This directory intentionally holds no code; baseline and skill conditions share
`../scripts/run_eval.py`.
