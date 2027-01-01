# Research Methodology

## Question

Which failure patterns actually cause AI coding agents to produce unreliable engineering work,
which existing Agent Skills address them, and what evidence-backed procedures reduce those
failures without adding false-positive noise?

## Evidence hierarchy

1. **Primary research** — peer-reviewed or preprint papers with traceable identifiers (arXiv ID +
   version, DOI). Abstracts/metadata fetched from the official API on 2027-01-01; claims in this
   repository are limited to what the fetched abstract/paper text states.
2. **Standards and official documentation** — Agent Skills specification, OWASP ASVS/LLM Top 10,
   NIST SSDF, SLSA, Google Engineering Practices, provider documentation. Verified reachable
   (HTTP 200) and read for the specific rule cited.
3. **University course material and recorded lectures** — MIT OCW 6.005 readings, MIT Missing
   Semester 2026 lecture pages and auto-generated subtitles, plus other public lectures.
   Metadata verified via page fetch / `yt-dlp`; subtitles downloaded for four videos. Timestamps in
   `COURSE_AND_LECTURE_FINDINGS.md` come from subtitle cues and are approximate. Auto-generated
   subtitles can contain transcription errors, so lecture claims are used as supporting engineering
   practice, not as statistical evidence.
4. **Competitor skill inspection** — actual `SKILL.md` files, tests, evals, and licenses from
   shallow clones in `/tmp/opencode/research/`. Judgments are about inspected files only.
5. **Engineering control** — where no external source states a rule, the taxonomy and skills mark
   it `engineering_control` in `research/source-registry.yaml`. These are proposed controls, not
   empirical findings.

## What was not done

- No original human-subject experiment, survey, or model benchmark was invented.
- No statistics (percentages, frequencies, failure rates) are reported unless a cited source
  reports them. Statements like "commonly" are avoided where evidence is only qualitative.
- NotebookLM was not used for source synthesis because authentication could not be completed in
  this environment (`nlm login` requires interactive Google OAuth in a browser). See
  `docs/NOTEBOOKLM.md`. The research does not depend on NotebookLM.
- Model-based evaluation of all 15 skills across multiple models was not completed; the harness is
  provided and a limited smoke run may be recorded in `evals/reports/`. Results are reported as
  observed, with sample size.

## Verification log (2027-01-01)

- arXiv API (`export.arxiv.org/api/query`) metadata for 5 papers matched titles/authors/dates;
  version numbers recorded.
- Crossref API metadata for 2 journal articles (DOIs `10.1016/j.jss.2024.112204`,
  `10.1016/j.jss.2023.111734`).
- GitHub REST API (`gh api repos/...`) for 7 repositories: stars, license, push date.
- HTTP 200 checks for standards/education URLs listed in `SOURCE_LEDGER.md` and
  `COURSE_AND_LECTURE_FINDINGS.md`.
- `yt-dlp --skip-download --print "%(title)s | %(duration)s s"` for video metadata; auto-subtitles
  saved under `/tmp/opencode/subs/` (not committed).
- Local inspection commands: `rg`, `sed`, `wc -l`, `ls`, `git log` inside cloned repos.

## Bias and limitations

- Search coverage is English-language and centered on widely indexed papers/repos.
- Star counts measure attention, not correctness; they are recorded only as repository metadata.
- Competitor comparison reflects repository state on 2027-01-01; projects change.
- Auto-generated captions may misquote; conclusions relying only on captions are labelled
  low/medium confidence.
- The taxonomy's category boundaries are a design choice; it is versioned in
  `research/failure-taxonomy.yaml` and can be revised with evidence.

## Updating sources

Add a new source to `research/source-registry.yaml` with a stable key and verification date before
citing it in a skill or document. Add failure patterns to `research/failure-taxonomy.yaml`, then run:

```bash
python3 scripts/build_taxonomy_docs.py
python3 scripts/build_taxonomy_docs.py --check
```
