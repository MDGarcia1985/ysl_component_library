import hashlib
import json
import runpy
import subprocess
import sys
import os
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

    def test_schema_and_semantics(self):
        helpers = runpy.run_path(str(ROOT / 'tests/schema_review_support.py'))
        validator = runpy.run_path(str(ROOT / 'tests/test_schema_review.py'))['validator']()
        documents = [helpers['load_review_yaml'](p.read_text(encoding='utf-8')) for p in sorted((ROOT / 'hardware').rglob('definition.yml'))]
        for board in documents:
            self.assertEqual(list(validator.iter_errors(board)), [], board['id'])
        self.assertEqual(helpers['semantic_errors'](documents), [])

    def test_index_and_cli(self):
        index = json.loads((ROOT / 'catalog-index.json').read_text(encoding='utf-8'))
        expected = [{'path': p.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted((ROOT / 'hardware').rglob('definition.yml'))]
        self.assertEqual(index['definitions'], expected)
        env = {**os.environ, 'PYTHONPATH': str(ROOT / 'src')}
        command = [sys.executable, '-m', 'ysl_components', '--catalog', str(ROOT)]
        for args in (['validate'], ['show', 'holybro/pixhawk-6c'], ['pin', 'holybro/pixhawk-6c', 'telem1_2']):
            result = subprocess.run(command + args, env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
