# NotebookLM MCP/CLI Integration

NotebookLM was requested as a research/synthesis aid. This document records exactly what was
installed, what was verified, and where the environment blocked authenticated use.

## Installed and verified

- `notebooklm-mcp-cli` **0.21.5** installed with `uv tool install notebooklm-mcp-cli`.
- Binaries present: `/root/.local/bin/nlm`, `/root/.local/bin/notebooklm-mcp`.
- NotebookLM skill installed for OpenCode: `nlm skill install opencode` →
  `/root/.config/opencode/skills/nlm-skill` (version 0.21.5, matching the package).
- MCP server `gemini-notebook-mcp` added to the OpenCode config
  (`~/.config/opencode/opencode.jsonc`, executable `/root/.local/bin/notebooklm-mcp`), with backup
  `opencode.jsonc.bak.pre-nlm-20270101-044850`. A shadowing `opencode.json` was removed after
  confirming it shadowed the JSONC config.
- Upstream documentation fetched for install/auth/MCP usage from
  `github.com/jacob-bd/gemini-notebook-mcp-cli`.

## Blocker: Google authentication

Observed outputs on 2027-01-01:

```text
$ nlm notebook list
Error: Profile 'default' not found. Run 'nlm login' first.

$ nlm auth storage set protected
OS credential store unavailable or locked
```

- `nlm login` requires an interactive browser Google OAuth flow, which cannot be completed
  unattended in this environment.
- No profile exists, so neither CLI commands nor the MCP server can reach a notebook.
- The MCP server was not connectivity-tested because it depends on the same credentials.

**NotebookLM was therefore not used to produce research claims in this repository.** All sources
were verified directly via arXiv/Crossref/GitHub/HTTP fetches and local inspection; see
`research/RESEARCH_METHODOLOGY.md`. The blocker does not affect the skills, taxonomy, or evals.

## Completing the setup on a machine with a browser

```bash
# 1. Interactive login (opens browser or prints a URL)
nlm login

# 2. Verify profile and notebooks
nlm profile status
nlm notebook list
```

If the OS keyring is unavailable and `nlm auth storage set protected` fails, use the tool's
documented fallback storage mode only on a trusted machine (do not store tokens in a shared or
synced folder).

## Alternative server inspected

`moodRobotics/notebooklm-mcp-server` (<https://github.com/moodRobotics/notebooklm-mcp-server>, MIT)
was also inspected on 2027-01-01. It is a TypeScript/npm package, `notebooklm-mcp-server`
**4.0.2** (Node.js `>=18`). A temporary install under `/tmp/opencode/nlm-mood` (not a global
install) verified:

- `notebooklm-mcp-server --help` lists `server` (default) and `auth` commands.
- A stdio MCP `initialize` request returned protocol `2025-06-18` and server info
  `notebooklm-mcp-server` version `4.0.2`.
- A subsequent `tools/list` returned **47 tools** covering notebooks, sources, query/chat,
  research, studio artifacts, notes, sharing, and auth refresh.
- Startup printed: `Warning: No session data found. Please run 'notebooklm-mcp-server auth' to log in.`

Authentication uses a headed Chromium window (`npx notebooklm-mcp-server auth`) that saves session
cookies to `~/.notebooklm-mcp/auth.json`. In this environment `notebooklm-mcp-auth` cannot launch
because there is no XServer for a headed browser, and unattended Google sign-in is not possible.
The project README also warns that accounts enforcing Device Bound Session Credentials (DBSC) may
reject exported cookies. The server therefore hits the same authentication blocker and was not
added to the active OpenCode MCP configuration. The README notes that Google renamed NotebookLM to
Gemini Notebook in July 2026; the installed `notebooklm-mcp-cli` and this repository keep the
NotebookLM naming.

## Optional research workflow once authenticated

1. Create a notebook: `nlm notebook create "AI Engineering Assurance Research"`.
2. Add the primary sources listed in `research/source-registry.yaml` (arXiv URLs, standards pages,
   official docs). Add only URLs that are already verified there.
3. Ask for an evidence-grounded synthesis that distinguishes paper claims from proposals, for
   example: "List failure modes of AI coding agents reported in these sources, with the source for
   each. Mark any claim not present in the sources as unsupported."
4. Treat NotebookLM output as a lead, not a citation: every claim added to this repo must be
   traced back to the primary source metadata in `SOURCE_LEDGER.md`.

Do not commit NotebookLM session artifacts, cookies, or browser profiles.
