# SPDX-License-Identifier: MPL-2.0
"""File: tests/test_motor_catalog.py. Terminal contracts and independent Rev 6.2 checks.
Author: Codex. Contact: Pending confirmation. Decision: DEV-2026-12-15-001.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


def cli(*args, code=0):
    """Invoke the public command from outside the repository and verify its exit contract."""
    call = subprocess.run([sys.executable, '-B', '-m', 'ysl_components', '--catalog',
                           str(ROOT), 'motor', *args], cwd=ROOT.parent, capture_output=True,
                          text=True, env={**os.environ, 'PYTHONPATH': str(ROOT / 'src')})
    if call.returncode != code:
        raise AssertionError((call.stderr or call.stdout)[:1000])
    return call.stdout


class TerminalTests(unittest.TestCase):
    def test_browse(self):
        result = json.loads(cli('browse', '--manufacturer', 'Pololu', '--voltage', '6',
                                '--ratio', '50', '--feedback', 'back', '--min-no-load-rpm', '600'))
        self.assertEqual([row['item'] for row in result['items']], ['5186'])

    def test_build_by_item(self):
        result = json.loads(cli('build', '--item', '5186'))
        self.assertEqual(result['motor']['technology'], 'brushed_dc')
        self.assertEqual(result['encoder']['measures'], 'motor_shaft')
        self.assertAlmostEqual(result['derived']['counts_per_output_rev'], 617.35384615)
        self.assertEqual(result['performance']['no_load_rpm'], 650)

    def test_build_by_criteria(self):
        result = yaml.safe_load(cli('build', '--motor', 'HPCB_6V', '--ratio', '50',
                                    '--feedback', 'side', '--format', 'yaml'))
        self.assertEqual(result['item'], '5187')
        self.assertEqual(result['option']['connector_orientation'], 'perpendicular')

    def test_ambiguity_and_missing(self):
        self.assertEqual(json.loads(cli('build', '--voltage', '6', code=4))['code'], 'AMBIGUOUS')
        self.assertEqual(json.loads(cli('build', '--item', '5186', '--voltage', '12', code=3))['code'],
                         'NOT_FOUND')

    def test_parts(self):
        result = json.loads(cli('parts', 'encoders', '--id', 'hall_12_cpr'))
        self.assertEqual(result['count'], 1)
        self.assertEqual(result['parts'][0]['record']['pins']['M1']['position'], 6)

    def test_unknown_rating_and_limit(self):
        self.assertEqual(json.loads(cli('browse', '--min-rated-torque-nm', '0'))['count'], 0)
        response = json.loads(cli('browse', '--min-peak-efficiency-pct', '1', '--limit', '2'))
        self.assertEqual(response['count'], 58 * 4)
        self.assertEqual(len(response['items']), 2)


class MotorTables(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / 'src'))
        cls.addClassCleanup(sys.path.pop, 0)
        from ysl_components import motors
        from ysl_components.loader import load_catalog
        cls.api = motors
        cls.catalog = load_catalog(ROOT)
        cls.family = next(f.document for f in cls.catalog.files
                          if f.document['id'] == 'pololu/micro-metal-gearmotors')
        cls.tables = motors.load_motors(cls.catalog)[0][cls.family['id']]

    def test_every_item(self):
        # Rev 6.2 page 4, A through D in printed row order, comma-separated ASCII.
        sku_map = {(v['motor'], v['gearbox'], v['option']): sku
                   for sku, v in self.tables['items'].items()}
        ordered = [sku_map[motor, ratio, option]
                   for motor in ('LP_6V', 'MP_6V', 'HP_6V', 'HPCB_6V', 'HPCB_12V')
                   for ratio in '5 10 15 30 50 75 100 150 210 250 298 380 1000'.split()
                   for option in ('bare', 'extended', 'back', 'side')]
        self.assertEqual(hashlib.sha256(','.join(ordered).encode('ascii')).hexdigest(),
                         '48b17bae173980d874c96bb4d68d649800a3ee5d22181f58e907a413b2c9ab4a')
        pairs = {}
        self.assertEqual(len(self.tables['items']), 260)
        for sku in self.tables['items']:
            product = self.api.assemble(self.family, self.tables, sku)
            row = product['selection']
            pairs.setdefault((row['motor'], row['gearbox']), set()).add(row['option'])
            self.assertEqual(product['encoder'] is not None, row['option'] in {'back', 'side'})
            perf = product['performance']
            self.assertEqual('max_power_W' in perf, not perf.get('damage_risk_at_max_power', False))
        self.assertEqual(len(pairs), 65)
        self.assertTrue(all(s == {'back', 'side', 'bare', 'extended'} for s in pairs.values()))

    def test_invalid_join(self):
        from copy import deepcopy
        for key, value in [('option', 'unlisted'), ('performance', 'LP_6V_5'), ('motor', 'invalid')]:
            tables = deepcopy(self.tables)
            tables['items']['5186'][key] = value
            with self.assertRaises(ValueError):
                self.api._validate(tables)

    def test_direct_drive_schema_and_duplicate_ids(self):
        from copy import copy
        from tempfile import TemporaryDirectory
        catalog = copy(self.catalog)
        with TemporaryDirectory() as folder:
            catalog.root = Path(folder)
            def write(section, records, filename):
                doc = dict(family=self.family['id'], motor_schema='1.0.0',
                           records=records, section=section)
                (catalog.root / filename).write_text(yaml.safe_dump(doc), encoding='utf-8')

            disk = dict(technology='brushless_dc', supply='dc', motion='rotary',
                        flux='axial', control='servo', construction=['pcb'])
            step = dict(technology='stepper', motion='rotary', flux='radial',
                        step_angle_deg=1.8, supply='pulsed', phases=2)
            custom = dict(technology='x-example.new_drive', supply='dc', motion='linear')
            records = dict(disk=disk, step=step, custom=custom)
            write('items', {key: dict(motor=key) for key in records}, 'items.motor.yml')
            write('motors', records, 'drives.motor.yml')
            groups, digest = self.api.load_motors(catalog)
            self.assertEqual(digest, self.api.load_motors(catalog)[1])
            for key in records:
                product = self.api.assemble(self.family, groups[self.family['id']], key)
                self.assertIsNone(product['gearbox'])
                self.assertEqual(product['derived'], {})
            write('motors', records, 'copy.motor.yml')
            with self.assertRaisesRegex(ValueError, 'duplicate records'):
                self.api.load_motors(catalog)
            (catalog.root / 'copy.motor.yml').unlink()
            for bad in [dict(step_angle_deg=2), dict(rated_V='6'), dict(flux='axxial'),
                        dict(motion='linear', rated_rpm=2), dict(undocumented=1)]:
                write('motors', dict(records, disk={**disk, **bad}), 'drives.motor.yml')
                with self.assertRaises(ValueError):
                    self.api.load_motors(catalog)
