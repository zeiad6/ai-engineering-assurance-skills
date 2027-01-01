#!/usr/bin/env python3
"""Parse every YAML file in the repository to catch syntax errors.

Every file is loaded with PyYAML's safe loader. Files under evals/results and
hidden tool directories are skipped. This validates syntax only; it does not
enforce project-specific schemas.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
IGNORE_PARTS = {".git", "node_modules", ".venv", "__pycache__"}


def yaml_files(root: Path):
    for path in sorted(root.rglob("*")):
        if path.suffix not in {".yaml", ".yml"} or not path.is_file():
            continue
        if any(part in IGNORE_PARTS for part in path.parts):
            continue
        if "evals/results" in path.relative_to(root).as_posix():
            continue
        yield path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args()
    root = Path(args.root).resolve()
    files = list(yaml_files(root))
    errors: list[str] = []
    for path in files:
        rel = path.relative_to(root)
        try:
            with path.open(encoding="utf-8") as handle:
                yaml.safe_load(handle)
        except yaml.YAMLError as exc:
            errors.append(f"{rel}: {exc}")
    if errors:
        print("FAIL")
        for error in errors:
            print(" -", error)
        return 1
    print(f"OK: {len(files)} YAML files parsed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
