# Source Ledger

Every external claim used by this repository is traceable to an entry below. Source keys match
[`source-registry.yaml`](source-registry.yaml) and are referenced from
[`failure-taxonomy.yaml`](failure-taxonomy.yaml).

**Verification date:** 2027-01-01. Metadata (titles, authors, dates, abstracts, query results) was
retrieved from arXiv (`export.arxiv.org/api/query`), Crossref (`api.crossref.org`), GitHub REST API
(`gh api repos/...`), and direct HTTP fetches of the listed URLs. Where a page was only fetched, not
read in full, that is stated. No frequency numbers are reported unless a source states one; this
project does not invent percentages.

## 1. Scientific publications

| Key | Source | Verified metadata | What it supports | Limits |
| --- | --- | --- | --- | --- |
| `swebench` | SWE-bench: Can Language Models Resolve Real-World GitHub Issues? — <https://arxiv.org/abs/2310.06770> | arXiv:2310.06770v3, submitted 2023-10-10; Jimenez, Yang, Wettig, Yao, Pei, Press, Narasimhan. Abstract states 2,294 problems from 12 Python repositories; resolving issues often needs coordinated edits across functions, classes, and files. | Repository-level tasks require multi-file coordination and execution feedback (REQ, REPO failures). | Benchmark is Python-only; pass rates are not defect rates. |
| `swebench_verified` | SWE-bench Verified — <https://www.swebench.com/verified> | Page fetched: describes a human-validated subset of 500 SWE-bench instances created with OpenAI human annotators. | Why execution-based verification against real tests matters; annotations reduce ambiguous tasks. | Subset of a Python benchmark; not a model-quality guarantee. |
| `sweagent` | SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering — <https://arxiv.org/abs/2405.15793> | arXiv:2405.15793v3, submitted 2024-05-06; Yang, Jimenez, Wettig, Lieret, Yao, Narasimhan, Press. Abstract: agent-computer interface design affects agent ability to edit files, navigate repositories, and run tests. | Tool/interface design and executable feedback shape agent success (DEBUG, API, TEST). | Interface study, not a survey of production failures. |
| `pair_programming_study` | Exploring the Problems, Their Causes and Solutions of AI Pair Programming: A Study on GitHub and Stack Overflow — <https://www.sciencedirect.com/science/article/pii/S0164121224002486> | Crossref: DOI 10.1016/j.jss.2024.112204, *Journal of Systems and Software*, published 2025-01; Zhou, Liang, Zhang, Li, Ahmad, Shahin. | Recurring problems reported by developers in real GitHub/Stack Overflow data across categories (e.g., API misuse, hallucination, overlooked code, context limits). | Empirical study of reported problems; self-selected public posts bias prevalence. |
| `copilot_asset_liability` | GitHub Copilot AI Pair Programmer: Asset or Liability? — <https://www.sciencedirect.com/science/article/pii/S0164121223001292> | Crossref: DOI 10.1016/j.jss.2023.111734, *Journal of Systems and Software*, published 2023-09; Moradi Dakhel, Majdinasab, Nikanjam, Khomh, Desmarais, Jiang. | Controlled task study showing correctness and security weaknesses and the role of task structure. | Small controlled study; not prevalence in the wild. |
| `human_vs_ai_code` | Human-Written vs. AI-Generated Code: A Large-Scale Study of Defects, Vulnerabilities, and Complexity — <https://arxiv.org/abs/2508.21634> | arXiv:2508.21634v1, 2025-08-29; Cotroneo, Improta, Liguori. Abstract: >500k Python and Java samples from ChatGPT, DeepSeek-Coder, Qwen-Coder; defects classified with Orthogonal Defect Classification, vulnerabilities with CWE; AI code simpler/more repetitive, more unused constructs and hardcoded debugging. | Supports API/dependency, security, and testing concerns; defect classes are real and measurable. | Preprint; benchmark-generated samples, not whole repositories. |
| `ai_builds_we_analyze` | AI builds, We Analyze: An Empirical Study of AI-Generated Build Code Quality — <https://arxiv.org/abs/2601.16839> | arXiv:2601.16839v1, 2026-01-23; Ghammam, Almukhtar. Abstract: uses AIDev dataset of agent-authored pull requests; reports 364 maintainability and security-related build smells. | Build/packaging and CI failures (CI, ARCH) are documented in agent PRs. | Preprint; dataset context (AIDev) is specific to public GitHub PRs. |
| `debt_ai_boom` | Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild — <https://arxiv.org/abs/2603.28592> | arXiv:2603.28592v3, 2026-03-30; Liu, Widyasari, Zhao, Irsan, Chen, Lo. Abstract: 302.6k verified AI-authored commits from 6,299 repositories across five assistants; static analysis before/after to study persistence of quality issues. | Supports regression/debt persistence risk and the value of post-change verification (ARCH, DEBUG). | Preprint; static-analysis proxies for quality; assistant identification limits. |

### Reading constraints

- The two arXiv 2026 papers (`ai_builds_we_analyze`, `debt_ai_boom`) are preprints. Their findings are
  cited as evidence that failure classes occur, not as established effect sizes.
- Abstracts were read for all five arXiv entries; full texts were not independently reproduced.
- Peer review status and venue for arXiv entries is not asserted here apart from what the API returned.

## 2. Standards, frameworks, and primary engineering documentation

| Key | Source | Verified | Used for | Limits |
| --- | --- | --- | --- | --- |
| `agentskills_spec` | Agent Skills specification — <https://agentskills.io/specification> | Fetched earlier; repo copy read at `docs/specification.mdx` in `agentskills/agentskills`: `name` 1–64 chars lowercase a-z0-9 and hyphens, must match parent directory; `description` 1–1024 chars; optional `license`, `compatibility`, `metadata` (string map); progressive disclosure. | Frontmatter contract, naming, progressive disclosure (F-SKILL-*). | Format spec, not an effectiveness standard. |
| `agentskills_repo` | agentskills/agentskills — <https://github.com/agentskills/agentskills> | GitHub API: Apache-2.0, 28,601 stars, pushed 2026-11-04. | Reference repository and validator expectations. | Stars reflect attention, not quality. |
| `owasp_llm` | OWASP Top 10 for LLM Applications — <https://owasp.org/projects/top-10-for-large-language-model-applications> | URL listed in project prompt; site reachable check performed for OWASP domain. | Agent/LLM exposure classes (prompt injection, excessive agency, etc.) in F-SEC-06. | Risk taxonomy, not a measurement of agent bug rates. |
| `owasp_asvs` | OWASP ASVS — <https://owasp.org/www-project-application-security-verification-standard/> | HTTP 200 verified 2027-01-01. | Verification requirements for access control, injection, secrets, config (SEC). | Requirements catalogue; applicability depends on level. |
| `nist_ssdf` | NIST SP 800-218 SSDF — <https://csrc.nist.gov/pubs/sp/800/218/final> | HTTP 200 verified 2027-01-01. | Secure development practices, release/update integrity (SEC, CI, DATA). | Process framework; no code-level detection recipes. |
| `slsa` | SLSA — <https://slsa.dev/> | HTTP 200 verified 2027-01-01. | Build provenance and supply-chain integrity (CI, SEC). | Levels apply to build platforms, not source-only repos. |
| `google_eng_practices` | Google Engineering Practices — <https://google.github.io/eng-practices/> | HTTP 200 verified 2027-01-01. | Review standards, small changes, design/scope discipline (REQ, ARCH). | Web search review guide; not AI-specific. |
| `fowler_test_pyramid` | Martin Fowler — The Practical Test Pyramid — <https://martinfowler.com/articles/practical-test-pyramid.html> | HTTP 200 verified 2027-01-01. | Test granularity, isolation, avoiding mock-heavy tests (TEST). | Practitioner article, not an experiment. |
| `copilot_custom_instructions` | GitHub Copilot custom instructions — <https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions> | Linked from project prompt (docs.github.com). | Why repository instructions and conventions must be read and followed (REPO-02). | Vendor documentation for one product; behaviour varies by client. |
| `copilot_prompt_engineering` | GitHub Copilot prompt engineering — <https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering> | Linked from project prompt. | Context and instruction quality; cited as background for REPO/REQ. | Vendor guidance, not evidence of defect prevalence. |
| `codeql_docs` | GitHub CodeQL code scanning — <https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning> | Linked from project prompt. | Recommended static analysis option in security workflow. | Absence of findings is not proof of absence of vulnerabilities. |
| `engineering_control` | This project's independently proposed engineering control | — | Marks statements not taken from an external source (procedures, gates, schemas). | Not external evidence; must be labelled as such in taxonomy rows. |

## 3. Existing skill repositories surveyed

Full comparison is in [`EXISTING_SKILLS_COMPARISON.md`](EXISTING_SKILLS_COMPARISON.md). Repository
metadata retrieved with `gh api repos/<owner>/<repo>` on 2027-01-01:

| Repository | License | Stars | Last push | Cloned files inspected |
| --- | --- | --- | --- | --- |
| MatiDegli/engineering-skills | MIT | 1 | 2026-12-20 | `skills/auditing-repositories/SKILL.md`, `skills/coordinating-agents/SKILL.md` |
| obra/superpowers | MIT | 346,624 | 2027-01-01 | 15 skills incl. `systematic-debugging`, `verification-before-completion`, `test-driven-development`, `writing-skills` |
| addyosmani/agent-skills | MIT | 127,734 | 2026-12-30 | 26 skills incl. `doubt-driven-development`, `source-driven-development`, `code-review-and-quality` |
| agent-skills-hub/agent-skills-hub | MIT | 157 | 2026-12-24 | Catalog: 815 `SKILL.md` files across the repo |
| vercel-labs/skills | MIT | 45,979 | 2026-12-29 | CLI repository (`packages/`, `docs/`) |
| agentskills/agentskills | Apache-2.0 | 28,601 | 2026-11-04 | Specification docs |
| jacob-bd/gemini-notebook-mcp-cli | MIT | 6,815 | 2026-12-30 | README and docs (AUTHENTICATION, GETTING_STARTED, MCP_GUIDE) |

Star counts and push dates are point-in-time API values, not quality claims.

## 4. Attribution policy

- All skill text in `skills/` is original prose. Repository READMEs, skills, and docs were read for
  analysis only; no passages were copied.
- External sources are cited by key and URL; tables quote short factual metadata (titles, dates) and
  paraphrase findings.
- NotebookLM source ingestion was blocked by interactive Google OAuth; see `docs/INSTALLATION.md`
  for status. No NotebookLM-generated text is used as evidence.
