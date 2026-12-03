import json
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / 'hardware/controllers/holybro/pixhawk_6c'

class PixhawkCatalogTests(unittest.TestCase):
    def test_json_parity_and_registry(self):
        board = yaml.safe_load((COMPONENT / 'definition.yml').read_text(encoding='utf-8'))
        self.assertEqual(board, json.loads((COMPONENT / 'definition.json').read_text(encoding='utf-8')))
        registry = json.loads((ROOT / 'schemas/identity-registry.json').read_text(encoding='utf-8'))
        entry = next(item for item in registry['entries'] if item['id'] == board['id'])
        self.assertEqual(entry['definition_path'], 'hardware/controllers/holybro/pixhawk_6c/definition.yml')
        self.assertEqual(set(entry['variant_selectors']), set(board['variants']))
        self.assertEqual(len(board['pins']), 113)
        self.assertEqual(len(board['connectors']), 19)
        self.assertEqual(len(board['interfaces']), 22)
        self.assertEqual(board['verification']['status'], 'not_verified')
        for pin in board['pins'].values():
            if 'location' in pin:
                self.assertIn(pin['location']['connector'], board['connectors'])
