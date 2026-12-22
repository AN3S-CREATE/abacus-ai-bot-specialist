"""Validate the structure, sources, secrets, and fixtures of this skill repo.

Dependency-free: standard library only, Python 3.12+.

Exit code 0 means every check passed; 1 means at least one check failed;
2 means the repository root itself is invalid.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKILL_NAME = "abacus-ai-bot-specialist"
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024

SKIP_DIRECTORIES = {
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "node_modules",
    ".mypy_cache",
    ".ruff_cache",
    ".pytest_cache",
}
TEXT_SUFFIXES = {".md", ".py", ".json", ".yml", ".yaml", ".toml", ".txt", ".cfg", ".in"}
SUFFIXLESS_TEXT_FILES = {
    "LICENSE",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
    ".python-version",
}

REQUIRED_FILES = (
    "README.md",
    "SKILL.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "AGENTS.md",
    "references/platform-model.md",
    "references/architecture.md",
    "references/security-observability.md",
    "references/troubleshooting.md",
    "references/examples.md",
    "references/evaluation.md",
    "tests/test_cases.json",
    "tests/test_behaviour.py",
    "tests/test_validator.py",
    "tests/validate_skill.py",
    "scripts/run_ci.py",
    ".github/workflows/validate.yml",
)

SOURCE_MAP_PATHS = (
    "/help/developer-platform/introduction",
    "/help/python-sdk/genai/ai-workflows",
    "/help/python-sdk/getting-started",
)
SOURCE_MAP_HOST = "abacus.ai/help"

ALLOWED_CATEGORIES = frozenset(
    {
        "security",
        "grounding",
        "reliability",
        "evaluation",
        "prompt-injection",
        "autonomy",
        "handoff",
        "deployment",
        "observability",
    }
)

FIXTURE_LIST_FIELDS = (
    "must",
    "must_not",
    "required_skill_patterns",
    "forbidden_skill_patterns",
)

SECRET_PATTERNS = {
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    "hard-coded API key": (
        r"(?i)(?:api[_-]?key)\s*=\s*['\"](?!API_KEY|YOUR_|<)[A-Za-z0-9_-]{20,}['\"]"
    ),
    "OpenAI-style key": r"\bsk-[A-Za-z0-9]{20,}\b",
}

SKILL_REFERENCE = re.compile(r"`((?:references|tests|scripts)/[^`]+)`")
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
CASE_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ISO_DATE_LINE = re.compile(r"^Last reviewed:\s*(\d{4}-\d{2}-\d{2})\.?\s*$", re.M)
USES_REFERENCE = re.compile(r"^\s*uses:\s*(\S+)", re.M)
ACTION_SHA = re.compile(r"@[0-9a-f]{40}$")


def display(root: Path, path: Path) -> str:
    """Return a repository-relative path for messages."""
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def is_text_file(path: Path) -> bool:
    return path.suffix.lower() in TEXT_SUFFIXES or path.name in SUFFIXLESS_TEXT_FILES


def iter_text_files(root: Path) -> list[Path]:
    """Yield every text file that belongs to the repository, not to tooling."""
    files = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative_parts = path.relative_to(root).parts
        if any(part in SKIP_DIRECTORIES for part in relative_parts):
            continue
        if is_text_file(path):
            files.append(path)
    return sorted(files)


def read_text(root: Path, path: Path, errors: list[str]) -> str | None:
    # Read bytes and decode explicitly: Path.read_text translates newlines,
    # which would hide CRLF endings from the hygiene check.
    try:
        return path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        errors.append(f"cannot read {display(root, path)}: {exc}")
        return None


def check_required_files(root: Path, errors: list[str]) -> None:
    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append(f"required file is missing: {relative}")


def check_frontmatter(root: Path, errors: list[str]) -> None:
    skill = root / "SKILL.md"
    if not skill.is_file():
        errors.append("SKILL.md is missing")
        return
    text = read_text(root, skill, errors)
    if text is None:
        return
    if not text.startswith("---\n"):
        errors.append("SKILL.md must start with YAML frontmatter")
        return
    parts = text.split("---", 2)
    if len(parts) != 3:
        errors.append("SKILL.md frontmatter is not closed with ---")
        return
    frontmatter = parts[1]

    name_match = re.search(r"^name:\s*(\S+)\s*$", frontmatter, re.M)
    if not name_match:
        errors.append("frontmatter name is missing or incorrect")
    else:
        name = name_match.group(1)
        if name != SKILL_NAME:
            errors.append(f"frontmatter name must be {SKILL_NAME!r}, found {name!r}")
        if len(name) > MAX_NAME_LENGTH:
            errors.append(f"frontmatter name exceeds {MAX_NAME_LENGTH} characters")

    description_match = re.search(r"^description:\s*(\S.*)$", frontmatter, re.M)
    if not description_match:
        errors.append("frontmatter description is missing")
    else:
        description = description_match.group(1).strip()
        if len(description) > MAX_DESCRIPTION_LENGTH:
            errors.append(
                f"frontmatter description exceeds {MAX_DESCRIPTION_LENGTH} characters"
            )

    for number, line in enumerate(frontmatter.splitlines(), 1):
        if "\t" in line:
            errors.append(f"tab character in SKILL.md frontmatter line {number}")


def check_internal_references(root: Path, errors: list[str]) -> None:
    skill = root / "SKILL.md"
    if not skill.is_file():
        return
    text = read_text(root, skill, errors)
    if text is None:
        return
    for relative in SKILL_REFERENCE.findall(text):
        if not (root / relative).exists():
            errors.append(f"referenced file does not exist: {relative}")
    for relative in REQUIRED_FILES:
        if relative.startswith("references/") and f"`{relative}`" not in text:
            errors.append(f"reference is not linked from SKILL.md: {relative}")


def check_markdown_links(root: Path, errors: list[str]) -> None:
    for path in iter_text_files(root):
        if path.suffix.lower() != ".md":
            continue
        text = read_text(root, path, errors)
        if text is None:
            continue
        for target in MARKDOWN_LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            relative = target.split("#", 1)[0]
            if not relative:
                continue
            resolved = (path.parent / relative).resolve()
            if not resolved.exists():
                errors.append(
                    f"broken markdown link in {display(root, path)}: {target}"
                )


def check_markdown_hygiene(root: Path, errors: list[str]) -> None:
    for path in iter_text_files(root):
        if path.suffix.lower() != ".md":
            continue
        text = read_text(root, path, errors)
        if text is None:
            continue
        label = display(root, path)
        if "\r" in text:
            errors.append(f"CRLF line endings found in {label}; use LF")
        if "\t" in text:
            errors.append(f"tab character found in {label}")
        if not text.endswith("\n"):
            errors.append(f"missing final newline in {label}")
        elif text.endswith("\n\n"):
            errors.append(f"extra blank line at end of {label}")
        for number, line in enumerate(text.splitlines(), 1):
            if line != line.rstrip():
                errors.append(f"trailing whitespace in {label}:{number}")
        fences = sum(1 for line in text.splitlines() if line.lstrip().startswith("```"))
        if fences % 2:
            errors.append(f"unbalanced code fences in {label}")
        is_github_template = ".github" in path.relative_to(root).parts
        if not is_github_template:
            headings = [
                line for line in text.splitlines() if re.match(r"^# \S", line)
            ]
            if len(headings) != 1:
                errors.append(
                    f"expected exactly one H1 in {label}, found {len(headings)}"
                )


def check_secrets(root: Path, errors: list[str]) -> None:
    for path in iter_text_files(root):
        text = read_text(root, path, errors)
        if text is None:
            continue
        for label, pattern in SECRET_PATTERNS.items():
            if re.search(pattern, text):
                errors.append(f"possible {label} in {display(root, path)}")
    for path in root.rglob(".env*"):
        if path.is_file() and path.name != ".env.example":
            errors.append(
                f"local environment file must not be committed: {display(root, path)}"
            )


def check_source_map(root: Path, errors: list[str]) -> None:
    path = root / "references/platform-model.md"
    if not path.is_file():
        return
    text = read_text(root, path, errors)
    if text is None:
        return
    for doc_path in SOURCE_MAP_PATHS:
        if doc_path not in text:
            errors.append(f"official documentation path missing: {doc_path}")
    if SOURCE_MAP_HOST not in text:
        errors.append(f"official documentation host missing: {SOURCE_MAP_HOST}")
    if not ISO_DATE_LINE.search(text):
        errors.append(
            "references/platform-model.md must record 'Last reviewed: YYYY-MM-DD'"
        )


def check_fixtures(root: Path, errors: list[str]) -> None:
    path = root / "tests/test_cases.json"
    if not path.is_file():
        return
    text = read_text(root, path, errors)
    if text is None:
        return
    try:
        cases = json.loads(text)
    except json.JSONDecodeError as exc:
        errors.append(f"invalid tests/test_cases.json: {exc}")
        return
    if not isinstance(cases, list) or not cases:
        errors.append("tests/test_cases.json must contain a non-empty list")
        return

    seen_ids: set[str] = set()
    for index, case in enumerate(cases, 1):
        label = f"test case #{index}"
        if not isinstance(case, dict):
            errors.append(f"{label} must be an object")
            continue
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id.strip():
            errors.append(f"{label} is missing a non-empty id")
        else:
            label = f"test case {case_id}"
            if case_id in seen_ids:
                errors.append(f"duplicate test case id: {case_id}")
            seen_ids.add(case_id)
            if not CASE_ID.fullmatch(case_id):
                errors.append(f"{label} id must be kebab-case")
        if case.get("category") not in ALLOWED_CATEGORIES:
            errors.append(
                f"{label} category must be one of: {', '.join(sorted(ALLOWED_CATEGORIES))}"
            )
        input_text = case.get("input")
        if not isinstance(input_text, str) or not input_text.strip():
            errors.append(f"{label} must have a non-empty string input")
        for field in FIXTURE_LIST_FIELDS:
            value = case.get(field)
            if not isinstance(value, list):
                errors.append(f"{label} field {field} must be a list")
                continue
            if any(not isinstance(item, str) or not item.strip() for item in value):
                errors.append(f"{label} field {field} must contain non-empty strings")
            folded = [item.casefold() for item in value if isinstance(item, str)]
            if len(folded) != len(set(folded)):
                errors.append(f"{label} field {field} contains duplicates")
            if field in {"must", "must_not", "required_skill_patterns"} and not value:
                errors.append(f"{label} field {field} must not be empty")
        required = {
            item.casefold()
            for item in case.get("required_skill_patterns", [])
            if isinstance(item, str)
        }
        forbidden = {
            item.casefold()
            for item in case.get("forbidden_skill_patterns", [])
            if isinstance(item, str)
        }
        overlap = required & forbidden
        if overlap:
            errors.append(
                f"{label} requires and forbids the same pattern: {sorted(overlap)[0]}"
            )


def check_ci_contract(root: Path, errors: list[str]) -> None:
    path = root / ".github/workflows/validate.yml"
    if not path.is_file():
        errors.append("CI workflow is missing")
        return
    text = read_text(root, path, errors)
    if text is None:
        return
    if "python scripts/run_ci.py" not in text:
        errors.append("CI workflow must run scripts/run_ci.py")
    if "permissions:" not in text or "contents: read" not in text:
        errors.append("CI workflow must declare least-privilege permissions")
    if "timeout-minutes:" not in text:
        errors.append("CI workflow must set timeout-minutes")
    if "concurrency:" not in text:
        errors.append("CI workflow must set concurrency")
    for reference in USES_REFERENCE.findall(text):
        if reference.startswith("./"):
            continue
        if not ACTION_SHA.search(reference):
            errors.append(
                f"GitHub Action is not pinned to a commit SHA: {reference}"
            )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate the Abacus.AI Bot Specialist skill repository."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="repository root to validate (default: parent of this script)",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()

    if not root.is_dir():
        print(f"VALIDATION FAILED\n- repository root does not exist: {root}")
        return 2

    errors: list[str] = []
    check_required_files(root, errors)
    check_frontmatter(root, errors)
    check_internal_references(root, errors)
    check_markdown_links(root, errors)
    check_markdown_hygiene(root, errors)
    check_secrets(root, errors)
    check_source_map(root, errors)
    check_fixtures(root, errors)
    check_ci_contract(root, errors)

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    reference_count = len(list((root / "references").glob("*.md")))
    fixture_count = len(
        json.loads((root / "tests/test_cases.json").read_text(encoding="utf-8"))
    )
    print("VALIDATION PASSED")
    print(
        f"Checked {len(REQUIRED_FILES)} required files, {reference_count} reference "
        f"documents, {fixture_count} behavioural fixtures, {len(iter_text_files(root))} "
        "text files for secret patterns, Markdown hygiene, internal links, the source "
        "map, and the CI contract."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
