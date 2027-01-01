#!/usr/bin/env python3
"""Render the failure taxonomy Markdown from its YAML source of truth.

Usage: python3 scripts/build_taxonomy_docs.py [--check]
--check exits 1 when the generated files are stale instead of writing them.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TAXONOMY = ROOT / "research" / "failure-taxonomy.yaml"
REGISTRY = ROOT / "research" / "source-registry.yaml"
OUT_TAXONOMY = ROOT / "research" / "FAILURE_TAXONOMY.md"
OUT_MAPPING = ROOT / "research" / "FAILURE_TO_SKILL_MAPPING.md"
OUT_MATRIX = ROOT / "research" / "SOURCE_TO_SKILL_MATRIX.md"
COURSE_FINDINGS = ROOT / "research" / "COURSE_AND_LECTURE_FINDINGS.md"
FIXTURES_DIR = ROOT / "evals" / "fixtures"
SKILLS_DIR = ROOT / "skills"

ORDER = [
    "requirements-planning", "repository-context", "api-dependency",
    "implementation-completeness", "testing", "debugging",
    "architecture-maintainability", "security", "data-integrity",
    "performance-resilience", "integration-compatibility",
    "build-cicd-release", "documentation-delivery",
    "ui-accessibility-i18n", "multi-agent", "skill-quality",
]


def yaml_list(items: list[str]) -> str:
    return "; ".join(items)


def render_taxonomy(tax: dict, sources: dict) -> str:
    cats = tax["categories"]
    failures = tax["failures"]
    lines: list[str] = []
    lines.append("<!-- GENERATED FILE: edit research/failure-taxonomy.yaml then run scripts/build_taxonomy_docs.py -->")
    lines.append("# Failure Taxonomy")
    lines.append("")
    lines.append("This is the canonical failure database for AI Engineering Assurance Skills. "
                 "It contains **{} failure patterns** across **{} categories**. "
                 "Each pattern has a stable ID (used by evaluation scenarios and findings reports), "
                 "a root cause, evidence sources, detection signals, repair guidance, verification, "
                 "false-positive controls, approval conditions, and linked skills.".format(
                     len(failures), len(cats)))
    lines.append("")
    lines.append("The machine-readable source of truth is [`failure-taxonomy.yaml`](failure-taxonomy.yaml). "
                 "Source keys map to entries in [`SOURCE_LEDGER.md`](SOURCE_LEDGER.md) through "
                 "[`source-registry.yaml`](source-registry.yaml). `engineering_control` marks controls "
                 "proposed independently by this project rather than taken from a source.")
    lines.append("")
    lines.append("**Reading the evidence column.** Verified external sources support the failure class or "
                 "control direction; they do not prove that every model exhibits every pattern at the stated "
                 "frequency. Frequency is qualitative and never invented. Preprints are marked as such in the "
                 "source ledger. Confidence reflects the strength of evidence plus field experience, not a "
                 "statistical estimate.")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| Category | Prefix | Patterns | Primary skill |")
    lines.append("| --- | --- | --- | --- |")
    for key in ORDER:
        meta = cats[key]
        count = sum(1 for f in failures if f["category"] == key)
        lines.append(f"| {meta['title']} | F-{meta['prefix']} | {count} | `{meta['skill']}` |")
    lines.append("")
    lines.append("Severity scale: **Critical** (data loss, security compromise, or false completion claims), "
                 "**High** (broken functionality, hidden regressions, major security/reliability risk), "
                 "**Medium** (maintainability, bounded inefficiency, degraded UX), **Low** (cosmetic or advisory). "
                 "Likelihood is a qualitative triage aid, not a measured probability.")
    lines.append("")

    for key in ORDER:
        meta = cats[key]
        group = [f for f in failures if f["category"] == key]
        lines.append(f"## {meta['title']} (`F-{meta['prefix']}`)")
        lines.append("")
        lines.append(f"Primary skill: [`{meta['skill']}`](../skills/{meta['skill']}/SKILL.md). "
                     f"Patterns: {len(group)}.")
        lines.append("")
        lines.append("| ID | Failure | Severity | Likelihood | Confidence |")
        lines.append("| --- | --- | --- | --- | --- |")
        for f in group:
            lines.append(f"| [{f['id']}](#{f['id'].lower()}) | {f['name']} | {f['severity']} | {f['likelihood']} | {f['confidence']} |")
        lines.append("")
        for f in group:
            lines.append(f"### {f['id']}")
            lines.append("")
            lines.append(f"**{f['name']}** — {f['description']}")
            lines.append("")
            srcs = ", ".join(f"`{s}`" for s in f["evidence"])
            lines.append(f"- **Category:** `{f['category']}` ({meta['title']})")
            lines.append(f"- **Root cause:** {f['root_cause']}")
            lines.append(f"- **Evidence sources:** {srcs}")
            lines.append(f"- **Frequency evidence:** {f['frequency']}")
            lines.append(f"- **Severity / likelihood / confidence:** {f['severity']} / {f['likelihood']} / {f['confidence']}")
            lines.append(f"- **Applicable project types:** {f['applies_to']}")
            lines.append(f"- **Detection signals:** {yaml_list(f['detection'])}")
            lines.append(f"- **Required inspection:** {yaml_list(f['inspect'])}")
            lines.append(f"- **Verification procedure:** {f['verification']}")
            lines.append(f"- **Recommended repair:** {f['repair']}")
            lines.append(f"- **Regression prevention:** {f['prevention']}")
            lines.append(f"- **False-positive risks:** {f['false_positive_risks']}")
            lines.append(f"- **Human approval:** {f['approval']}")
            skill_links = ", ".join(f"[`{s}`](../skills/{s}/SKILL.md)" for s in f["skills"])
            lines.append(f"- **Related skills:** {skill_links}")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_mapping(tax: dict) -> str:
    cats = tax["categories"]
    failures = tax["failures"]
    by_skill: dict[str, list[dict]] = defaultdict(list)
    for f in failures:
        for s in f["skills"]:
            by_skill[s].append(f)
    lines: list[str] = []
    lines.append("<!-- GENERATED FILE: edit research/failure-taxonomy.yaml then run scripts/build_taxonomy_docs.py -->")
    lines.append("# Failure-to-Skill Mapping")
    lines.append("")
    lines.append("Every failure pattern in [`FAILURE_TAXONOMY.md`](FAILURE_TAXONOMY.md) maps to at least one skill. "
                 "The orchestrator routes by category and symptom; specialized skills load only when relevant.")
    lines.append("")
    lines.append("| Skill | Failure IDs | Count |")
    lines.append("| --- | --- | --- |")
    skill_names = ["ai-engineering-assurance"] + sorted({c["skill"] for c in cats.values()})
    for s in skill_names:
        items = by_skill.get(s, [])
        ids = ", ".join(f["id"] for f in items)
        lines.append(f"| [`{s}`](../skills/{s}/SKILL.md) | {ids or '—'} | {len(items)} |")
    lines.append("")
    lines.append("## Category to primary skill")
    lines.append("")
    lines.append("| Category | Primary skill | Patterns |")
    lines.append("| --- | --- | --- |")
    for key in ORDER:
        meta = cats[key]
        count = sum(1 for f in failures if f["category"] == key)
        lines.append(f"| {meta['title']} | `{meta['skill']}` | {count} |")
    lines.append("")
    lines.append("## Coverage check")
    lines.append("")
    all_skills = set(skill_names)
    used = set(by_skill)
    missing = sorted(all_skills - used)
    if missing:
        lines.append("Skills without mapped failures: " + ", ".join(f"`{m}`" for m in missing))
    else:
        lines.append("Every skill in the ecosystem maps to at least one failure pattern.")
    lines.append("")
    lines.append("The orchestration skill `ai-engineering-assurance` is cross-cutting and is listed for every "
                 "failure pattern only through routing in its own SKILL.md, not duplicated here; the table above "
                 "shows it as a coordination skill with its direct mappings recorded in the taxonomy file.")
    lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def fixture_coverage() -> dict[str, list[str]]:
    coverage: dict[str, list[str]] = defaultdict(list)
    if not FIXTURES_DIR.exists():
        return coverage
    for gt_path in sorted(FIXTURES_DIR.glob("*/ground_truth.json")):
        gt = json.loads(gt_path.read_text(encoding="utf-8"))
        for defect in gt.get("defects", []):
            coverage[defect["failure_id"]].append(gt_path.parent.name)
    return coverage


def course_observation_rows(failures: list[dict]) -> list[tuple[str, str, str]]:
    """Extract C-xx observations and the failure IDs each mentions."""
    if not COURSE_FINDINGS.exists():
        return []
    text = COURSE_FINDINGS.read_text(encoding="utf-8")
    rows: list[tuple[str, str, str]] = []
    for match in re.finditer(r"^## (C-\d+) — (.+?)$", text, re.M):
        start = match.end()
        next_heading = re.search(r"^## ", text[start:], re.M)
        body = text[start:start + next_heading.start()] if next_heading else text[start:]
        ids: list[str] = []
        for fid in re.findall(r"\bF-[A-Z]+-\d+\b", body):
            if fid not in ids:
                ids.append(fid)
        rows.append((match.group(1), match.group(2).strip(), ", ".join(ids) or "—"))
    return rows


def render_source_matrix(tax: dict, sources: dict) -> str:
    failures = tax["failures"]
    coverage = fixture_coverage()
    by_id = {f["id"]: f for f in failures}
    lines: list[str] = []
    lines.append("<!-- GENERATED FILE: edit research/failure-taxonomy.yaml or source-registry.yaml, then run scripts/build_taxonomy_docs.py -->")
    lines.append("# Source-to-Skill Traceability Matrix")
    lines.append("")
    lines.append("Permanent traceability from verified sources to failure patterns, skills, and evaluation "
                 "scenarios. It implements the conversion chain "
                 "`source → verified observation → failure ID → detection/repair skill → evaluation scenario`.")
    lines.append("")
    lines.append("Source keys refer to [`SOURCE_LEDGER.md`](SOURCE_LEDGER.md) and [`source-registry.yaml`](source-registry.yaml). "
                 "`engineering_control` marks controls proposed by this project rather than taken from an external source. "
                 "Fixture names refer to [`evals/fixtures`](../evals/fixtures).")
    lines.append("")
    lines.append("## External sources")
    lines.append("")
    lines.append("| Source | Type | Failure IDs supported | Mapped skills | Evaluation fixture |")
    lines.append("| --- | --- | --- | --- | --- |")
    for key, meta in sources.items():
        ids = [f["id"] for f in failures if key in f["evidence"]]
        skills = sorted({s for fid in ids for s in by_id[fid]["skills"]})
        fixtures = sorted({fx for fid in ids for fx in coverage.get(fid, [])})
        title = meta.get("title", key).replace("|", "\\|")
        url = meta.get("url", "")
        if url and not url.startswith(("http://", "https://", "mailto:")):
            url = Path(url).name
        link = f"[`{key}`]({url})" if url else f"`{key}`"
        lines.append(
            f"| {link} — {title} | {meta.get('type', '')} | {', '.join(ids) or '—'} | "
            f"{', '.join(f'`{s}`' for s in skills) or '—'} | {', '.join(f'`{fx}`' for fx in fixtures) or '—'} |"
        )
    lines.append("")
    lines.append("## Course and lecture observations")
    lines.append("")
    lines.append("Course/lecture sources are documented in [`COURSE_AND_LECTURE_FINDINGS.md`](COURSE_AND_LECTURE_FINDINGS.md), "
                 "including URLs, publication dates, transcript availability, and limitations.")
    lines.append("")
    course_rows = course_observation_rows(failures)
    if course_rows:
        lines.append("| Observation | Topic | Failure IDs referenced | Mapped skills |")
        lines.append("| --- | --- | --- | --- |")
        for cid, title, ids in course_rows:
            id_list = [x.strip() for x in ids.split(",") if x.strip() in by_id]
            skills = sorted({s for fid in id_list for s in by_id[fid]["skills"]})
            lines.append(
                f"| {cid} | {title} | {', '.join(id_list) or '—'} | "
                f"{', '.join(f'`{s}`' for s in skills) or '—'} |"
            )
        lines.append("")
    else:
        lines.append("No course observation headings were found.")
        lines.append("")
    lines.append("## Evaluation scenario coverage")
    lines.append("")
    lines.append("| Fixture | Failure IDs seeded | Skills exercised |")
    lines.append("| --- | --- | --- |")
    for gt_path in sorted(FIXTURES_DIR.glob("*/ground_truth.json")):
        gt = json.loads(gt_path.read_text(encoding="utf-8"))
        ids = [d["failure_id"] for d in gt.get("defects", [])]
        skills = sorted({s for fid in ids for s in by_id.get(fid, {}).get("skills", [])})
        lines.append(
            f"| `{gt_path.parent.name}` | {', '.join(ids) or '— (clean control)'} | "
            f"{', '.join(f'`{s}`' for s in skills) or '—'} |"
        )
    covered = set(coverage)
    total = len(failures)
    lines.append("")
    lines.append(f"**Coverage:** {len(covered)} of {total} failure IDs have a seeded evaluation fixture. "
                 "Patterns without a fixture are documented and mapped to skills but are not yet benchmarked.")
    lines.append("")
    uncovered_by_cat: list[str] = []
    for key in ORDER:
        meta = tax["categories"][key]
        ids = [f["id"] for f in failures if f["category"] == key and f["id"] not in covered]
        if ids:
            uncovered_by_cat.append(f"- {meta['title']}: {', '.join(ids)}")
    if uncovered_by_cat:
        lines.append("Patterns without a seeded fixture yet:")
        lines.append("")
        lines.extend(uncovered_by_cat)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    tax = yaml.safe_load(TAXONOMY.read_text())
    registry = yaml.safe_load(REGISTRY.read_text())["sources"]
    known = set(registry)
    for f in tax["failures"]:
        unknown = [s for s in f["evidence"] if s not in known]
        if unknown:
            print(f"{f['id']}: unknown source keys {unknown}", file=sys.stderr)
            return 1
    taxonomy_md = render_taxonomy(tax, registry)
    mapping_md = render_mapping(tax)
    matrix_md = render_source_matrix(tax, registry)
    outputs = {OUT_TAXONOMY: taxonomy_md, OUT_MAPPING: mapping_md, OUT_MATRIX: matrix_md}
    if args.check:
        stale = [str(p.relative_to(ROOT)) for p, text in outputs.items()
                 if not p.exists() or p.read_text() != text]
        if stale:
            print("Stale generated files:", ", ".join(stale), file=sys.stderr)
            return 1
        print("Taxonomy docs are up to date.")
        return 0
    for p, text in outputs.items():
        p.write_text(text)
        print(f"wrote {p.relative_to(ROOT)} ({len(text.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
