#!/usr/bin/env python3
"""Validate Agent Skills structure, frontmatter, and required assurance sections."""
from __future__ import annotations
import re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REQUIRED_FRONT = ("name", "description", "license")
REQUIRED_SECTIONS = (
    ("Purpose", r"^## Purpose\b"),
    ("Activation conditions", r"^## Activation conditions\b"),
    ("Scope", r"^## Scope\b"),
    ("Required evidence", r"^## (Required evidence|Inputs and required evidence)"),
    ("Procedure", r"^## Procedure\b"),
    ("Detection rules", r"^## Detection"),
    ("Severity classification", r"^## Severity"),
    ("Repair instructions", r"^## Repair"),
    ("Verification", r"^## Verification\b"),
    ("Regression prevention", r"^## Regression prevention\b"),
    ("False-positive controls", r"^## False-positive controls\b"),
    ("Escalation", r"^## Escalation"),
    ("Final reporting", r"^## Final report"),
    ("References", r"^## References\b"),
)

def parse(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing opening frontmatter delimiter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("missing closing frontmatter delimiter")
    fm_text = text[4:end]
    body = text[end + 5:]
    fm = yaml.safe_load(fm_text)
    if not isinstance(fm, dict):
        raise ValueError("frontmatter is not a mapping")
    return fm, body, text

def main() -> int:
    errors = []
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    seen = set()
    for d in dirs:
        p = d / "SKILL.md"
        if not p.exists():
            errors.append(f"{d.name}: missing SKILL.md")
            continue
        try:
            fm, body, text = parse(p)
        except Exception as exc:
            errors.append(f"{d.name}: frontmatter error: {exc}")
            continue
        name = fm.get("name")
        if name != d.name:
            errors.append(f"{d.name}: name {name!r} does not match directory")
        if not isinstance(name, str) or not NAME_RE.match(name or ""):
            errors.append(f"{d.name}: invalid name format")
        if name in seen:
            errors.append(f"{name}: duplicate skill name")
        seen.add(name)
        desc = fm.get("description")
        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"{d.name}: missing description")
        elif len(desc) > 1024:
            errors.append(f"{d.name}: description {len(desc)} > 1024 chars")
        for key in REQUIRED_FRONT:
            if key not in fm:
                errors.append(f"{d.name}: missing frontmatter key {key}")
        lic = fm.get("license")
        if lic is not None and not isinstance(lic, str):
            errors.append(f"{d.name}: license must be string")
        meta = fm.get("metadata")
        if meta is not None:
            if not isinstance(meta, dict):
                errors.append(f"{d.name}: metadata must be mapping")
            else:
                for k, v in meta.items():
                    if not isinstance(k, str) or not isinstance(v, str):
                        errors.append(f"{d.name}: metadata {k!r} must have string value")
        for label, pattern in REQUIRED_SECTIONS:
            if not re.search(pattern, body, re.M):
                errors.append(f"{d.name}: missing required section {label}")
        for bad in ("claude-", "gpt-", "deepseek-", "gemini-"):
            if re.search(rf"\b{bad}[a-z0-9.-]*\b", body, re.I):
                errors.append(f"{d.name}: model-specific token {bad!r} in body")
        if len(text.splitlines()) > 450:
            errors.append(f"{d.name}: body exceeds 450 lines ({len(text.splitlines())})")
    if not dirs:
        errors.append("no skills found")
    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print(f"OK: {len(dirs)} skills valid")
    return 0

if __name__ == "__main__":
    sys.exit(main())
