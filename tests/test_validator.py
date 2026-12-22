"""Negative self-tests: prove the validator rejects tampered repositories.

Each test works on a throwaway copy of the repository, so the real working
tree is never modified. A validator that cannot fail is not a validator.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORED = shutil.ignore_patterns("__pycache__", ".git", "*.pyc")


def write_lf(path: Path, text: str) -> None:
    """Write UTF-8 with LF endings regardless of the host platform."""
    path.write_bytes(text.encode("utf-8"))


class ValidatorSelfTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / "repo"
        shutil.copytree(ROOT, self.repo, ignore=IGNORED)

    def run_validator(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(self.repo / "tests" / "validate_skill.py"),
                "--root",
                str(self.repo),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )

    def assert_rejected(self, expected: str) -> None:
        result = self.run_validator()
        combined = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0, combined)
        self.assertIn(expected, combined)

    def test_pristine_copy_passes(self) -> None:
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("VALIDATION PASSED", result.stdout)

    def test_missing_required_file_is_rejected(self) -> None:
        (self.repo / "README.md").unlink()
        self.assert_rejected("required file is missing: README.md")

    def test_wrong_frontmatter_name_is_rejected(self) -> None:
        skill = self.repo / "SKILL.md"
        write_lf(
            skill,
            skill.read_text(encoding="utf-8").replace(
                "name: abacus-ai-bot-specialist", "name: some-other-skill", 1
            ),
        )
        self.assert_rejected("frontmatter name must be")

    def test_hard_coded_secret_is_rejected(self) -> None:
        target = self.repo / "references" / "examples.md"
        # Split so this test file never contains a literal key itself.
        fake_key = "sk_live_" + "ABCDEFGHIJKLMNOPQRSTUV"
        with target.open("a", encoding="utf-8") as handle:
            handle.write(f'\napi_key = "{fake_key}"\n')
        self.assert_rejected("hard-coded API key")

    def test_duplicate_fixture_id_is_rejected(self) -> None:
        path = self.repo / "tests" / "test_cases.json"
        cases = json.loads(path.read_text(encoding="utf-8"))
        cases.append(dict(cases[0]))
        write_lf(path, json.dumps(cases, indent=2) + "\n")
        self.assert_rejected("duplicate test case id")

    def test_missing_source_map_path_is_rejected(self) -> None:
        path = self.repo / "references" / "platform-model.md"
        text = path.read_text(encoding="utf-8").replace(
            "/help/python-sdk/getting-started", "/help/removed-page"
        )
        write_lf(path, text)
        self.assert_rejected("official documentation path missing")

    def test_tab_in_reference_is_rejected(self) -> None:
        path = self.repo / "references" / "architecture.md"
        write_lf(
            path,
            path.read_text(encoding="utf-8") + "\nTabbed line.\t\n",
        )
        self.assert_rejected("tab character found")

    def test_broken_internal_reference_is_rejected(self) -> None:
        skill = self.repo / "SKILL.md"
        text = skill.read_text(encoding="utf-8").replace(
            "`references/evaluation.md`", "`references/does-not-exist.md`", 1
        )
        write_lf(skill, text)
        self.assert_rejected("referenced file does not exist")

    def test_crlf_markdown_is_rejected(self) -> None:
        path = self.repo / "references" / "troubleshooting.md"
        data = path.read_text(encoding="utf-8").replace("\n", "\r\n")
        path.write_bytes(data.encode("utf-8"))
        self.assert_rejected("CRLF line endings")

    def test_unbalanced_code_fence_is_rejected(self) -> None:
        path = self.repo / "references" / "examples.md"
        write_lf(
            path,
            path.read_text(encoding="utf-8") + "\n```python\nprint('unclosed')\n",
        )
        self.assert_rejected("unbalanced code fences")

    def test_unpinned_github_action_is_rejected(self) -> None:
        path = self.repo / ".github" / "workflows" / "validate.yml"
        text = re.sub(
            r"(uses:\s*\S+)@[0-9a-f]{40}",
            r"\1@v4",
            path.read_text(encoding="utf-8"),
            count=1,
        )
        path.write_text(text, encoding="utf-8", newline="\n")
        self.assert_rejected("not pinned to a commit SHA")


if __name__ == "__main__":
    unittest.main()
