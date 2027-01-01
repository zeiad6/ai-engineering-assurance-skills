---
name: repository-context-verification
description: >-
  Establishes ground truth about a repository before editing: actual structure, project instructions,
  pinned versions, dependency lockfiles, build and test commands, module ownership, and uncommitted
  user changes. Use when starting work in an unfamiliar or existing repository, before the first
  edit in a session, when a command or path is assumed rather than observed, when AGENTS.md or
  CONTRIBUTING rules must be applied, when uncommitted changes exist, or when environment/toolchain
  versions may differ from memory.
license: MIT
metadata:
  author: "Zeidex (zeiad6)"
  version: "1.0.0"
  category: repository-context
---

# Repository Context Verification

## Purpose

Prevent F-REPO-01..05, F-REQ-04, and F-INT-03: editing before inspecting, ignoring instructions,
touching the wrong files, overwriting user work, and assuming a stale environment. Produce a short
context record backed by observed output before any edit.

## Scope

Covers repository state, instructions, toolchain versions, canonical commands, layout/ownership, and preservation of uncommitted user work before editing.

## Activation conditions

- First action in any existing repository (unless the task is a pure read-only question).
- A file path, package manager, runtime version, test command, or build command is about to be used.
- `git status` shows uncommitted changes.
- Instruction files or lint/format configs exist that could constrain the change.

## Required evidence (all observed, not remembered)

| Fact | How to observe |
| --- | --- |
| Working tree state | `git status --short`, `git branch --show-current`, `git diff --stat` |
| Project instructions | Locate and read `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `CONTRIBUTING*`, `README*`, `.cursorrules`, `.editorconfig` |
| Language/runtime versions | Manifest + lockfile + version files (`.nvmrc`, `.python-version`, `rust-toolchain*`, `go.mod`, `global.json`, `Dockerfile`) |
| Package manager | Lockfile presence (`package-lock.json`/`pnpm-lock.yaml`/`uv.lock`/`poetry.lock`/`Cargo.lock`/`go.sum`) and `packageManager` field |
| Canonical commands | `package.json` scripts, `Makefile`, `justfile`, `pyproject.toml`, `tox.ini`, CI workflow `run:` lines |
| Layout and entry points | `git ls-files`, top-level dirs, entry files (`main.*`, `app/`, `cmd/`, `src/index.*`) |
| Existing tests | Test dirs and one runnable test command; check whether the command actually collects tests |
| Uncommitted user diff | `git diff` content (not just stat) for files you will touch |

Never rely on a tool name from documentation without confirming it exists (`command -v`).

## Procedure

1. **Inventory** — run `git status --short`, `git branch --show-current`, `git ls-files | head -200`.
2. **Instructions** — find and read all agent/contribution instruction files. Extract binding rules
   (required commands, forbidden actions, style, branch/commit rules) into a checklist.
3. **Toolchain** — read manifests and lockfiles; run the project's own version/check commands
   (e.g., `node -v`, `python -V`, `uv run python -V`) and record them.
4. **Commands** — identify the exact test, lint, type-check, and build commands from the repo (CI
   files are a good source). Run the cheapest one to confirm it works before changing code.
5. **Search before creating** — for the symbol/concept in the task, search with `rg`/`git grep` and
   check callers. Identify the authoritative module; note generated or vendored directories.
6. **Protect user work** — record the pre-existing diff summary and file list. Do not overwrite
   whole files containing unrelated edits; preserve hunks.
7. **Write the context record** (compact, in your working notes or report, not as a repo file
   unless asked):

```text
Stack: <language + version> | Package manager: <tool + lockfile>
Instructions: <files> -> <binding rules>
Commands: test=<...> lint=<...> build=<...>
Layout: <key dirs> | Authoritative files for task: <paths>
Dirty files before edit: <list> (preserved: yes/no)
Unknowns: <items needing confirmation>
```

## Detection signals

- Edit planned or made before any read of manifest/entry point (F-REPO-01).
- Instruction file exists but its rules are not reflected in the changes (F-REPO-02).
- New implementation next to an existing similarly named function; edit in generated/vendored path
  (F-REPO-03).
- Overwritten hunks or commit containing pre-existing unrelated diff (F-REPO-04).
- Command uses global tool version or remembered flag instead of project wrapper (F-REPO-05).
- Config key read in code but absent from example/env schema/deployment (F-INT-03).

## Severity

- **Critical:** overwriting or deleting uncommitted user work (F-REPO-04).
- **High:** editing without inspection (F-REPO-01), violating binding instructions (F-REPO-02),
  stale toolchain causing build/runtime failure (F-REPO-05).
- **Medium:** unverified assumption about layout/behaviour (F-REQ-04), config mismatch (F-INT-03).

## Repair

- Stop editing. Build the missing context record.
- Re-check existing edits against real files and instructions; revert only your own invalid hunks.
- Prefer additive edits within existing modules; regenerate generated files from source.
- If user changes need modification, ask first and state which hunks.
- If conflicting instruction files exist, report the conflict and ask which takes precedence.

## Verification

- A command actually ran using the project-pinned toolchain and its output is recorded.
- Each binding instruction has a yes/no compliance entry in the report.
- `git diff` shows only intended hunks and no pre-existing user hunk disappeared.
- The authoritative file for each changed symbol is confirmed by search and callers.

## Regression prevention

- Re-run the project's canonical test command after edits; record exact command and exit code.
- Keep context facts in the final report so later sessions do not re-assume.
- If a stale-environment bug was found, document the pinned version/command in the project docs
  (only when the change is in scope).

## False-positive controls

- Small single-file standalone tasks need only the subset of context that affects them; state why.
- Monorepos: search only affected packages plus dependency graph, not every file.
- Generated files are legitimate to edit only when the generator is part of the repo workflow and the
  change is made in the source template too.

## Escalation / human approval

Ask before reverting or overwriting user-authored changes, before changing lockfiles/runtime
versions, and when instruction files contradict each other.

## Final report

Context record, binding rules checklist, commands confirmed to work, authoritative files, pre-existing
dirty files preserved, and any unresolved unknowns.

## References

- Failure IDs: F-REPO-01..05, F-REQ-04, F-INT-03.
- Source keys: `copilot_custom_instructions`, `agentskills_spec`, `swebench`, `nist_ssdf`.
