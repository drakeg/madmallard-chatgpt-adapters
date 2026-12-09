import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "adapters" / "filmcraft-editor"
SKILL = ROOT / "skills" / "mad-mallard-filmcraft-editor"

class FilmCraftEditorTests(unittest.TestCase):
    def test_manifests(self):
        for name in ("plugin.json", ".codex-plugin/plugin.json"):
            manifest = json.loads((ROOT / name).read_text())
            self.assertEqual(manifest["version"], "0.5.0")
            self.assertEqual(manifest["name"], "mad-mallard-filmcraft-editor")

    def test_workflow_contract(self):
        skill = (SKILL / "SKILL.md").read_text()
        self.assertIn("COLLABORATION.md", skill)
        self.assertIn("PRODUCTION.md", skill)
        collaboration = (SKILL / "COLLABORATION.md").read_text()
        for requirement in ("latest saved", "unsaved", "Do not restore deleted content", "source-time anchors", "global offset", "orphan", "mark stale", "Concurrent change", "human playback"):
            self.assertIn(requirement, collaboration)
        self.assertIn("COLLABORATION.md", (SKILL / "PRODUCTION.md").read_text())

    def test_fixtures(self):
        cases = []
        for name in ("evals.json", "production-evals.json", "collaboration-evals.json"):
            batch = json.loads((ROOT / name).read_text())
            self.assertGreaterEqual(len(batch), 8)
            cases.extend(batch)
        self.assertEqual({c["should_trigger"] for c in cases}, {True, False})
        for case in cases:
            self.assertIsInstance(case["should_trigger"], bool)
            self.assertTrue(case["prompt"] and case["expected_behavior"])
