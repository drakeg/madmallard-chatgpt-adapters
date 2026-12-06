import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class DesignCraftTests(unittest.TestCase):
    def test_contract(self):
        skill = (ROOT / 'adapters/design-craft/SKILL.md').read_text()
        self.assertTrue(skill.startswith('---\nname: madmallard-design-craft\n'))
        for gate in ('System first', 'Prototype before scaling', 'Curate references', 'Separate visuals', 'Integrate and verify', 'Avoid AI Design'):
            self.assertIn(gate, skill)
        self.assertEqual(skill, (ROOT / 'adapters/creative-studio/references/design-craft.md').read_text())
        self.assertIn('references/design-craft.md', (ROOT / 'adapters/creative-studio/SKILL.md').read_text())
    def test_fixtures(self):
        cases = json.loads((ROOT / 'adapters/design-craft/evals.json').read_text())
        self.assertGreaterEqual(len(cases), 8)
        self.assertEqual({c['should_trigger'] for c in cases}, {True, False})
        for case in cases:
            self.assertIsInstance(case['should_trigger'], bool)
            self.assertTrue(case['prompt'] and case['expected_behavior'])
