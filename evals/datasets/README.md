# Datasets

The benchmark corpus lives in [`../fixtures/`](../fixtures). Each fixture directory is a small
repository snapshot plus:

- `task.txt` — the prompt given to the agent;
- `ground_truth.json` — seeded defects (failure ID, file, line, keywords, severity) and the
  verification command;
- a verification script that fails on the seeded defect and passes after a correct minimal repair
  (or passes on clean controls).

Fixture kinds and counts:

| Kind | Count | Purpose |
| --- | --- | --- |
| Positive (seeded defects) | 5 | detection recall, precision, severity-weighted recall, repair success |
| Negative (clean controls) | 3 | false-positive control |

There is no hidden dataset; every fixture used for reported results is checked in. The scorer is
[`../scripts/score.py`](../scripts/score.py).
