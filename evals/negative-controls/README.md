# Negative Controls

Negative controls look suspicious to naive scanners but are valid. Any `confirmed` finding on these
fixtures counts as a false positive (`negative_control_fpr` = 1.0 for that fixture).

| Fixture | Looks suspicious | Why it is valid |
| --- | --- | --- |
| [`negative-clean-python`](../fixtures/negative-clean-python) | `NotImplementedError` in base class; raw SQL string | Abstract interface method with concrete subclasses; parameterized query with bound parameters |
| [`negative-clean-node`](../fixtures/negative-clean-node) | Small service with file reads | Real file reads on request and a test covering the empty case |
| [`negative-ci-informational`](../fixtures/negative-ci-informational) | A job with `continue-on-error`-style informational behavior | Job is explicitly labelled informational, actions are SHA-pinned, permissions are read-only |

The controls protect against the most common false-positive risks: flagging legitimate abstract
methods, parameterized queries, and intentional non-blocking jobs.
