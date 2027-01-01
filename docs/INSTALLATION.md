# Installation

The skills are plain [Agent Skills](https://agentskills.io/specification) folders. There is no
runtime dependency for using them: copy the folders into your agent client's skills directory, or
vendor them into a project.

## Option A — clone and copy into a client skills directory

```bash
git clone https://github.com/zeiad6/ai-engineering-assurance-skills.git
cd ai-engineering-assurance-skills

# OpenCode global skills directory (verified with `nlm skill install opencode`,
# which installs to ~/.config/opencode/skills/<name>/):
mkdir -p ~/.config/opencode/skills
cp -R skills/* ~/.config/opencode/skills/
```

For other Agent Skills clients, use the client's documented skills directory and copy the contents
of `skills/`. Keep the directory names; the frontmatter `name` must equal the directory name.

## Option B — project-local vendoring

```bash
mkdir -p <your-repo>/.agents/skills
cp -R skills/* <your-repo>/.agents/skills/
```

Use the location your client documents for project-scoped skills. Do not install all 14 specialist
skills into a tiny task setup if your client loads every skill description into context; the
orchestrator uses progressive disclosure and loads specialist bodies only when routed.

## Verify the install

```bash
python3 scripts/validate-skills.py
```

Expected output:

```text
OK: 15 skills valid
```

Then in a supported client, ask: "Audit this repository for unverified completion claims before I
merge." The orchestrator skill should activate; check your client's skill activation log if
available.

## Updating

Pull the repository and re-copy the folders. Breaking changes are listed in `CHANGELOG.md`.

## Uninstall

Remove the copied folders from the skills directory. No shared state is written by the skills.
