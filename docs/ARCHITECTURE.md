# Architecture

## Design principles

1. **Progressive disclosure** — only frontmatter descriptions are loaded by default; skill bodies
   and references load when the task matches. The orchestrator routes to the minimum set of
   specialist skills.
2. **Evidence over assertion** — every defect needs file:line or observed command output; every
   completion claim needs a command run in the current session.
3. **One owner per responsibility** — categories map to skills, and the orchestrator resolves
   overlaps (see `skills/ai-engineering-assurance/references/routing-matrix.md`).
4. **Repair is part of assurance** — skills do not stop at detection; each defines minimal repair,
   verification, and regression prevention.
5. **False positives are defects too** — clean negative-control fixtures and per-skill
   false-positive controls keep the system from inventing work.

## Repository architecture

```mermaid
flowchart TB
    subgraph Entry["Entry points"]
        U["User / agent task"]
        O["ai-engineering-assurance<br/>orchestrator skill"]
    end
    subgraph Knowledge["Versioned knowledge"]
        T["failure-taxonomy.yaml<br/>71 patterns · 16 categories"]
        S["source-registry.yaml<br/>verified sources"]
        R["research reports<br/>ledger · courses · comparison"]
    end
    subgraph Skills["14 specialist skills"]
        S1["repository-context-verification"]
        S2["requirements-traceability"]
        S3["api-and-dependency-reality-check"]
        S4["implementation-completeness"]
        S5["systematic-debugging-and-repair"]
        S6["test-quality-assurance"]
        S7["security-and-supply-chain-assurance"]
        S8["architecture-and-regression-control"]
        S9["data-integrity-and-migration-safety"]
        S10["performance-and-resilience"]
        S11["ci-cd-and-release-verification"]
        S12["multi-agent-coordination-integrity"]
        S13["ui-accessibility-and-i18n-assurance"]
        S14["skill-evaluation-engineering"]
    end
    subgraph Eval["Evaluation harness"]
        F["8 fixtures<br/>5 seeded-defect fixtures · 3 clean controls"]
        SC["score.py<br/>fixed metrics"]
        RUN["run_eval.py<br/>baseline vs skill"]
        RES["evals/results + reports"]
    end
    CI["GitHub Actions<br/>validation · security · evals"]
    U --> O
    O --> S1 & S2 & S3 & S4 & S5 & S6 & S7 & S8 & S9 & S10 & S11 & S12 & S13 & S14
    T --> O
    T --> Skills
    S --> T
    R --> T
    F --> RUN --> SC --> RES
    T --> RUN
    Skills --> RUN
    CI --> RES
```

## Skill anatomy

Each `skills/<name>/SKILL.md` has YAML frontmatter:

```yaml
name: <matches folder, lowercase hyphenated>
description: <trigger-rich, ≤1024 characters>
license: MIT
metadata:
  version: "1.0.0"
  category: <one of 16>
```

Body sections, in order: Purpose, Activation conditions, Scope, Required evidence, Procedure,
Detection signals, Severity, Repair, Verification, Regression prevention, False-positive controls,
Escalation / human approval, Final report, References. The validator in
`scripts/validate-skills.py` enforces these sections and frontmatter limits.

The orchestrator additionally owns:

- `references/report-contract.md` — `aia-report-v1` JSON and Markdown mirror.
- `references/routing-matrix.md` — detailed routing for ambiguous multi-area tasks.

## Failure taxonomy pipeline

```mermaid
flowchart LR
    Y["research/failure-taxonomy.yaml"] --> G["scripts/build_taxonomy_docs.py"]
    G --> A["research/FAILURE_TAXONOMY.md"]
    G --> B["research/FAILURE_TO_SKILL_MAPPING.md"]
    A --> O["orchestrator routing"]
    B --> V["skill-evaluation-engineering"]
```

`--check` fails when generated docs are stale, which keeps taxonomy edits honest. Every failure
entry carries a category, description, detection signal, repair guidance, severity, sources, and
mapped skills.

## Evaluation flow

```mermaid
sequenceDiagram
    participant H as run_eval.py
    participant F as fixture copy
    participant M as model (opencode run)
    participant S as score.py
    participant V as verification command
    H->>F: copy fixture to temp workdir
    H->>V: pre-check (must fail for positives / pass for clean)
    H->>M: baseline or skill-conditioned prompt
    M-->>H: transcript + <json-report>
    H->>V: post-check on modified working tree
    H->>S: findings + ground truth + verify exit code
    S-->>H: recall, precision, weighted recall, FP, repair success
```

- Baseline prompts exclude skill text. Skill prompts include the orchestrator and only the
  specialist skills mapped to the fixture's ground-truth failure IDs.
- Fixtures, prompts, model ID, and scoring code are fixed before scoring.
- Clean fixtures have no defects; any `confirmed` finding counts as a false positive. Positive
  fixtures count unmatched confirmed findings as false positives too.
- Model sampling is uncontrolled (one run per condition), so results are reported as a
  small-sample smoke benchmark, not a general ranking of models.

## Security and safety boundaries

- No skill authorizes destructive production actions, secret printing, third-party uploads, or
  force-pushes. Escalation rules require explicit human approval.
- Evaluation fixtures are synthetic and contain intentionally vulnerable patterns; they must
  never be deployed.
- CI workflows use read-only default permissions and pinned actions.
