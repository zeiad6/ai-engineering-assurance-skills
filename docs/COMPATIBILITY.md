# Compatibility

The skills follow the open [Agent Skills specification](https://agentskills.io/specification):
a folder per skill, a `SKILL.md` with YAML frontmatter (`name` equal to the folder name,
`description` within the spec limit), optional `license`/`metadata` fields, and progressive
disclosure (short frontmatter loaded first, body loaded on demand).

## Validation status

| Environment | Status | Evidence |
| --- | --- | --- |
| Agent Skills structural rules | Validated | `scripts/validate-skills.py` passes for all 15 skills; the same rules are described in the [specification](https://agentskills.io/specification). |
| OpenCode 2.5.1 | Evaluated; discovery checked | Evaluation harness ran `opencode run --model ...` with skill text injected (`evals/`); `/api/skill` listed all 15 IDs when the skills were copied into a project-local `.opencode/skills/` directory. |
| Claude Code | Not tested in this repository | Compatible skills-directory layout expected by the spec; no runtime test was run here. |
| Codex CLI | Not tested in this repository | No runtime test was run here. |
| Cursor | Not tested in this repository | No runtime test was run here. |
| GitHub Copilot coding agent | Not tested in this repository | No runtime test was run here. |
| Gemini CLI | Not tested in this repository | No runtime test was run here. |

"Not tested" means no configuration or activation check was executed in this environment.
The skills use standard Agent Skills frontmatter and portable procedures; they reference common
repository instruction files (`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`,
`.cursorrules`) only to locate project conventions, and they do not rely on vendor-specific
prompt syntax. That makes them portable by construction, not proven by test in every client.

## Installing in OpenCode

```bash
mkdir -p ~/.config/opencode/skills
cp -R skills/* ~/.config/opencode/skills/
```

OpenCode discovers `SKILL.md` files under its skills directory (the docs list
`~/.config/opencode/skills` and project `.opencode/skills`). The NotebookLM skill installed by
`nlm skill install opencode` lands in `~/.config/opencode/skills/<name>/`. A copy of all 15
skills in a temporary project's `.opencode/skills/` directory was listed by OpenCode 2.5.1
`GET /api/skill` with matching IDs and `skill://` paths. The recorded evaluation invoked
`opencode run` with skill text injected into the prompt, so the evaluation scores skill content,
not client auto-discovery.

## Installing in other Agent Skills clients

Use the client's documented skills directory and copy the `skills/` contents into it, keeping the
directory names unchanged. The frontmatter `name` must match the directory name. Because skill
descriptions are loaded into the model context, install the whole set only if your client allows
many skills; otherwise install the orchestrator plus the specialists you need.

## Tool assumptions

| Need | Primary command in skills | Alternative |
| --- | --- | --- |
| Repository state | `git status --short`, `git diff` | `hg status` on Mercurial repos |
| Code search | `rg` (ripgrep) | `grep -R`, editor/agent search |
| Tests | project's canonical command (`pytest`, `npm test`, `go test ./...`, `cargo test`) | the same command via task runner |
| Python dependency metadata | installed package metadata (`importlib.metadata`, `pip show`) | lockfile inspection |
| Node dependency metadata | `node_modules/<pkg>/package.json`, lockfile | registry tarball contents |
| Workflow syntax check | YAML parse + project CI linter if present | GitHub Actions log review |

If a required tool is missing, the skills require reporting the check as `blocked` rather than
assuming success.
