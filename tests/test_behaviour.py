from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "SKILL.md"
CASES_PATH = ROOT / "tests/test_cases.json"


class SkillBehaviourContractTests(unittest.TestCase):
    """Executable contracts proving that required behaviours are encoded in SKILL.md.

    These deterministic tests do not call a live language model. End-to-end response
    quality must be evaluated separately against a deployed assistant.
    """

    @classmethod
    def setUpClass(cls):
        cls.skill_text = SKILL_PATH.read_text(encoding="utf-8").casefold()
        cls.cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))

    def test_each_behaviour_contract_is_encoded(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                required = case.get("required_skill_patterns", [])
                forbidden = case.get("forbidden_skill_patterns", [])
                self.assertTrue(required, "each case needs at least one required pattern")
                for pattern in required:
                    self.assertIn(pattern.casefold(), self.skill_text)
                for pattern in forbidden:
                    self.assertNotIn(pattern.casefold(), self.skill_text)

    def test_case_ids_are_unique(self):
        ids = [case["id"] for case in self.cases]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
