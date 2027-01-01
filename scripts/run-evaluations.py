#!/usr/bin/env python3
"""Entry point wrapper for evals/scripts/run_eval.py."""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if __name__ == "__main__":
    sys.exit(subprocess.call([sys.executable, str(ROOT / "evals" / "scripts" / "run_eval.py"), *sys.argv[1:]]))
