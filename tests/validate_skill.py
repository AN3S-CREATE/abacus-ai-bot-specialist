from pathlib import Path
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
    if "\t" in path.read_text(encoding="utf-8"):
        errors.append(f"tab character found in {path.relative_to(ROOT)}")

if errors:
    print("VALIDATION FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("VALIDATION PASSED")
print("Checked frontmatter, required files, internal references, basic secret patterns, and markdown hygiene.")
