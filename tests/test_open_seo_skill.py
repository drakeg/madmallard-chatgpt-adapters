"""Offline regression checks for the version-controlled OpenSEO skill."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "adapters/open-seo/SKILL.md"
ADAPTER = ROOT / "adapters/open-seo/ADAPTER.md"


class OpenSeoSkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = SKILL.read_text(encoding="utf-8")
        cls.adapter = ADAPTER.read_text(encoding="utf-8")

    def test_skill_has_required_frontmatter(self):
        self.assertTrue(self.skill.startswith("---\n"))
        metadata = self.skill.split("---", 2)[1]
        self.assertIn("name: madmallard-open-seo", metadata)
        self.assertIn("description:", metadata)

    def test_source_and_skill_crosslinks(self):
        self.assertIn("https://github.com/every-app/open-seo", self.skill)
        self.assertIn("[SKILL.md](SKILL.md)", self.adapter)
        self.assertIn("plugins_6b02654f88148191bb3f365727809bc2", self.adapter)

    def test_measured_results_and_cost_controls(self):
        for keyword in ("Do not invent", "paid", "credentials", "acceptance criteria"):
            with self.subTest(keyword=keyword):
                self.assertIn(keyword.casefold(), self.skill.casefold())

    def test_documentation_distinguishes_local_from_account_wide(self):
        self.assertIn("localhost", self.adapter)
        self.assertIn("does **not** automatically update", self.adapter)
        self.assertIn("startup failure", self.adapter)
        self.assertIn("http://localhost:8032/api/health", self.adapter)


if __name__ == "__main__":
    unittest.main()
