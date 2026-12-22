"""Behavioural contracts proving required behaviour is encoded in this skill.

These deterministic tests do not call a live language model. They verify that
the instructions and the versioned fixtures stay aligned; end-to-end response
quality must be evaluated separately against a deployed assistant.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "SKILL.md"
CASES_PATH = ROOT / "tests" / "test_cases.json"
REFERENCES_DIR = ROOT / "references"
README_PATH = ROOT / "README.md"
WORKFLOW_PATH = ROOT / ".github" / "workflows" / "validate.yml"

MAX_DESCRIPTION_LENGTH = 1024


def read_frontmatter(text: str) -> str:
    """Return the YAML frontmatter of SKILL.md, or an empty string."""
    if not text.startswith("---\n"):
        return ""
    parts = text.split("---", 2)
    return parts[1] if len(parts) == 3 else ""


class SkillBehaviourContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.skill_text = SKILL_PATH.read_text(encoding="utf-8")
        cls.folded_skill = cls.skill_text.casefold()
        cls.cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))

    def test_each_behaviour_contract_is_encoded(self) -> None:
        for case in self.cases:
            with self.subTest(case=case["id"]):
                required = case.get("required_skill_patterns", [])
                forbidden = case.get("forbidden_skill_patterns", [])
                self.assertTrue(
                    required, "each case needs at least one required pattern"
                )
                for pattern in required:
                    self.assertIn(
                        pattern.casefold(),
                        self.folded_skill,
                        f"required pattern missing from SKILL.md: {pattern!r}",
                    )
                for pattern in forbidden:
                    self.assertNotIn(
                        pattern.casefold(),
                        self.folded_skill,
                        f"forbidden pattern present in SKILL.md: {pattern!r}",
                    )

    def test_case_ids_are_unique(self) -> None:
        ids = [case["id"] for case in self.cases]
        self.assertEqual(len(ids), len(set(ids)))

    def test_fixtures_declare_expected_and_prohibited_behaviour(self) -> None:
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["input"].strip())
                self.assertTrue(case["must"], "must must not be empty")
                self.assertTrue(case["must_not"], "must_not must not be empty")

    def test_frontmatter_identity_and_metadata_budget(self) -> None:
        frontmatter = read_frontmatter(self.skill_text)
        name = re.search(r"^name:\s*(\S+)\s*$", frontmatter, re.M)
        description = re.search(r"^description:\s*(\S.*)$", frontmatter, re.M)
        self.assertIsNotNone(name)
        self.assertIsNotNone(description)
        self.assertEqual(name.group(1), "abacus-ai-bot-specialist")
        self.assertLessEqual(len(description.group(1)), MAX_DESCRIPTION_LENGTH)

    def test_every_reference_is_linked_from_skill_and_readme(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")
        for path in sorted(REFERENCES_DIR.glob("*.md")):
            relative = f"references/{path.name}"
            with self.subTest(reference=relative):
                self.assertIn(f"`{relative}`", self.skill_text)
                self.assertIn(relative, readme)

    def test_pre_ship_commands_stay_in_sync_with_ci(self) -> None:
        workflow = WORKFLOW_PATH.read_text(encoding="utf-8")
        self.assertIn("python scripts/run_ci.py", workflow)
        self.assertIn("tests/validate_skill.py", self.skill_text)
        self.assertIn("unittest discover", self.skill_text)


if __name__ == "__main__":
    unittest.main()
