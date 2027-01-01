#!/usr/bin/env python3
"""Validate Markdown links, anchors, code fences, JSON examples, and Mermaid blocks.

Relative links and images must resolve to existing files. Links with a
`#fragment` into a local Markdown file must match a heading slug (GitHub-style).
External URLs are not fetched here; see docs/VALIDATION.md for optional external
link checks in CI.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
IGNORE_DIRS = {".git", "node_modules", ".venv", "__pycache__"}
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_IMG_RE = re.compile(r"<img[^>]*\ssrc=\"([^\"]+)\"")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
MERMAID_STARTERS = (
    "flowchart", "graph", "sequenceDiagram", "stateDiagram", "stateDiagram-v2",
    "classDiagram", "erDiagram", "journey", "gantt", "pie", "mindmap", "gitGraph",
    "timeline", "quadrantChart", "requirementDiagram", "C4Context",
)
FENCE_RE = re.compile(r"^(```|~~~)")


def md_files(root: Path):
    for path in sorted(root.rglob("*.md")):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if "evals/results" in path.as_posix():
            continue
        yield path


def slugify(heading: str) -> str:
    text = heading.strip().lower()
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_~]", "", text)
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text).strip("-")


def heading_slugs(text: str) -> set[str]:
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    for line in text.splitlines():
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if not match:
            continue
        base = slugify(match.group(2))
        if base in counts:
            counts[base] += 1
            slugs.add(f"{base}-{counts[base]}")
        else:
            counts[base] = 0
            slugs.add(base)
    return slugs


def strip_fenced_code(text: str) -> str:
    lines = []
    in_fence = False
    for line in text.splitlines():
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append(line)
    return "\n".join(lines)


def check_file(path: Path, root: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(root)
    visible = strip_fenced_code(text)
    own_slugs: set[str] | None = None
    for match in list(LINK_RE.finditer(visible)) + list(HTML_IMG_RE.finditer(visible)):
        target = match.group(1).strip()
        if target.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        if target.startswith("#"):
            target_path, anchor = "", target[1:]
            resolved = path
        else:
            target_path, _, anchor = target.partition("#")
            target_path = unquote(target_path)
            resolved = (path.parent / target_path).resolve()
        if target_path:
            if not resolved.exists():
                errors.append(f"{rel}: broken link -> {target}")
                continue
        if not anchor or not resolved.is_file() or resolved.suffix.lower() != ".md":
            continue
        if resolved == path:
            if own_slugs is None:
                own_slugs = heading_slugs(text)
            slugs = own_slugs
        else:
            slugs = heading_slugs(resolved.read_text(encoding="utf-8"))
        if unquote(anchor).lower() not in slugs:
            errors.append(f"{rel}: missing anchor -> {target}")
    in_block = False
    block_lang = ""
    buf: list[str] = []
    start_line = 0
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            if not in_block:
                in_block = True
                block_lang = stripped[3:].strip()
                buf = []
                start_line = lineno
            else:
                in_block = False
                if block_lang == "json":
                    content = "\n".join(buf)
                    if content.strip():
                        try:
                            json.loads(content)
                        except json.JSONDecodeError as exc:
                            errors.append(f"{rel}:{start_line}: invalid JSON block: {exc}")
                elif block_lang == "mermaid":
                    content = "\n".join(buf).strip()
                    if not content:
                        errors.append(f"{rel}:{start_line}: empty mermaid block")
                    else:
                        first = content.splitlines()[0].strip().split()[0]
                        if first not in MERMAID_STARTERS:
                            errors.append(f"{rel}:{start_line}: unknown mermaid diagram type {first!r}")
                        if content.count("{") != content.count("}"):
                            errors.append(f"{rel}:{start_line}: unbalanced braces in mermaid block")
            continue
        if in_block:
            buf.append(line)
    if in_block:
        errors.append(f"{rel}: unclosed code fence starting line {start_line}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args()
    root = Path(args.root).resolve()
    errors: list[str] = []
    files = list(md_files(root))
    for path in files:
        check_file(path, root, errors)
    if errors:
        print("FAIL")
        for error in errors:
            print(" -", error)
        return 1
    print(f"OK: {len(files)} markdown files valid (links, anchors, fences, JSON, mermaid)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
