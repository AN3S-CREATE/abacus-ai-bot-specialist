from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
COMMANDS = [
    [sys.executable, "-m", "compileall", "-q", "tests"],
    [sys.executable, "tests/validate_skill.py"],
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
]


def main():
    print(f"Running CI reproduction from {ROOT}", flush=True)
    for command in COMMANDS:
        print(f"+ {' '.join(command)}", flush=True)
        subprocess.run(command, cwd=ROOT, check=True)
    print("LOCAL CI PASSED", flush=True)


if __name__ == "__main__":
    main()
