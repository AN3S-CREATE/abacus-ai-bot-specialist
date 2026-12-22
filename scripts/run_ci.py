"""Dependency-free reproduction of the GitHub Actions validation job."""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMAND_TIMEOUT_SECONDS = 300

COMMANDS: tuple[tuple[str, list[str]], ...] = (
    (
        "Byte-compile test modules",
        [sys.executable, "-m", "compileall", "-q", "tests"],
    ),
    (
        "Validate repository structure",
        [sys.executable, "tests/validate_skill.py"],
    ),
    (
        "Run unit and contract tests",
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-p",
            "test_*.py",
            "-v",
        ],
    ),
)


def main() -> int:
    print(f"Running CI reproduction from {ROOT}", flush=True)
    started = time.perf_counter()
    for label, command in COMMANDS:
        print(f"\n== {label} ==", flush=True)
        print(f"+ {' '.join(command)}", flush=True)
        try:
            completed = subprocess.run(
                command, cwd=ROOT, timeout=COMMAND_TIMEOUT_SECONDS
            )
        except subprocess.TimeoutExpired:
            print(
                f"FAILED: {label} timed out after {COMMAND_TIMEOUT_SECONDS}s",
                file=sys.stderr,
            )
            return 1
        if completed.returncode != 0:
            print(
                f"FAILED: {label} exited with code {completed.returncode}",
                file=sys.stderr,
            )
            return completed.returncode
    elapsed = time.perf_counter() - started
    print(f"\nLOCAL CI PASSED in {elapsed:.1f}s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
