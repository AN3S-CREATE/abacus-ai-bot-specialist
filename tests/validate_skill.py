from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
REQUIRED = [
    ROOT / "README.md",
    ROOT / "references/platform-model.md",
    ROOT / "references/architecture.md",
    ROOT / "references/security-observability.md",
    ROOT / "references/troubleshooting.md",
    ROOT / "references/examples.md",
    ROOT / "references/evaluation.md",
    ROOT / "tests/test_cases.json",
    ROOT / "tests/test_behaviour.py",
]
errors = []

if not SKILL.exists():
    errors.append("SKILL.md is missing")
else:
    text = SKILL.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("SKILL.md must start with YAML frontmatter")
    parts = text.split("---", 2)
    frontmatter = parts[1] if len(parts) == 3 else ""
    if not re.search(r"^name:\s*abacus-ai-bot-specialist\s*$", frontmatter, re.M):
        errors.append("frontmatter name is missing or incorrect")
    if not re.search(r"^description:\s*\S", frontmatter, re.M):
        errors.append("frontmatter description is missing")
    for rel in re.findall(r"`((?:references|tests)/[^`]+)`", text):
        if not (ROOT / rel).exists():
            errors.append(f"referenced file does not exist: {rel}")

for path in REQUIRED:
    if not path.exists():
        errors.append(f"required file is missing: {path.relative_to(ROOT)}")

secret_patterns = {
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    "hard-coded Abacus key": r"(?i)(?:api[_-]?key)\s*=\s*['\"](?!API_KEY|YOUR_|<)[A-Za-z0-9_-]{20,}['\"]",
}
for path in [SKILL, *REQUIRED]:
    if path.exists():
        content = path.read_text(encoding="utf-8")
        for label, pattern in secret_patterns.items():
            if re.search(pattern, content):
                errors.append(f"possible {label} in {path.relative_to(ROOT)}")

for path in (ROOT / "references").glob("*.md") if (ROOT / "references").exists() else []:
    content = path.read_text(encoding="utf-8")
    if "\t" in content:
        errors.append(f"tab character found in {path.relative_to(ROOT)}")

source_map = ROOT / "references/platform-model.md"
if source_map.exists():
    source_text = source_map.read_text(encoding="utf-8")
    required_paths = [
        "/help/developer-platform/introduction",
        "/help/python-sdk/genai/ai-workflows",
        "/help/python-sdk/getting-started",
    ]
    for doc_path in required_paths:
        if doc_path not in source_text:
            errors.append(f"official documentation path missing: {doc_path}")

cases_path = ROOT / "tests/test_cases.json"
if cases_path.exists():
    try:
        cases = json.loads(cases_path.read_text(encoding="utf-8"))
        ids = [case.get("id") for case in cases]
        if not cases or any(not item for item in ids):
            errors.append("test_cases.json must contain cases with IDs")
        if len(ids) != len(set(ids)):
            errors.append("test_cases.json contains duplicate IDs")
        for case in cases:
            for field in (
                "category",
                "input",
                "must",
                "must_not",
                "required_skill_patterns",
                "forbidden_skill_patterns",
            ):
                if field not in case:
                    errors.append(f"test case {case.get('id', '<unknown>')} missing {field}")
            if not case.get("required_skill_patterns"):
                errors.append(f"test case {case.get('id', '<unknown>')} needs required_skill_patterns")
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"invalid tests/test_cases.json: {exc}")

if errors:
    print("VALIDATION FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("VALIDATION PASSED")
print("Checked frontmatter, required files, source map, test cases, internal references, secret patterns, and markdown hygiene.")
