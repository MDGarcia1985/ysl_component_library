# SPDX-FileCopyrightText: 2026 Michael Garcia and contributors
# SPDX-License-Identifier: MPL-2.0

"""Check DFRobot module selection and SKU-specific wiring through the source CLI."""

import json
from pathlib import Path
import unittest

import yaml

from test_query_contract import run_cli


ROOT = Path(__file__).resolve().parents[1]
MODELS = {
    'SEN0623': 'c1001',
    'SEN0610': 'c4001-12m',
    'SEN0609': 'c4001-25m',
    'SEN0691': 'c4002',
    'SEN0557': 'ld2410',
    'SEN0306': 'sen0306',
    'SEN0395': 'sen0395',
}


class RadarTests(unittest.TestCase):
    def query(self, *args):
        result = run_cli(list(args), ROOT)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)['result']

    def facts(self, sku):
        model = MODELS[sku].replace('-', '_')
        path = ROOT / 'hardware/sensors/dfrobot' / model / 'definition.json'
        return json.loads(path.read_text(encoding='utf-8'))['facts']

    def test_inventory(self):
        for term in ('mmWave', 'C4001'):
            with self.subTest(term=term):
                hits = self.query('search', '--text', term)['components']
                expected = ['dfrobot/' + m for m in MODELS.values()
                            if term == 'mmWave' or m.startswith('c4001-')]
                self.assertCountEqual([h['id'] for h in hits], expected)

    def test_documents_and_signals(self):
        for sku, model in MODELS.items():
            with self.subTest(sku=sku):
                path = ROOT / 'hardware/sensors/dfrobot' / model.replace('-', '_') / 'definition.yml'
                board = yaml.safe_load(path.read_text(encoding='utf-8'))
                self.assertEqual(board, json.loads(path.with_suffix('.json').read_text(encoding='utf-8')))
                self.assertEqual(board['id'], 'dfrobot/' + model)
                self.assertIn(sku, board['aliases'])
                self.assertNotIn('C4001', board['aliases'])
                self.assertEqual(board['sources']['manual']['url'], f'https://wiki.dfrobot.com/{sku.lower()}/')
                for interface in board['interfaces'].values():
                    self.assertTrue(set(interface['signals'].values()) <= board['pins'].keys())

    def test_c4001_connectors(self):
        long_range = self.query('show', 'SEN0609')
        self.assertEqual(self.query('interface', 'SEN0610', 'i2c')['signals'], {'scl': 'C_R', 'sda': 'D_T'})
        self.assertEqual(self.query('interface', 'SEN0610', 'uart')['signals'], {'rx': 'C_R', 'tx': 'D_T'})
        self.assertNotIn('i2c', long_range['interface_ids'])
        self.assertEqual(self.query('interface', 'SEN0609', 'status')['signals'], {'out': 'OUT'})
        speed = self.facts('SEN0609')['speed_measurement_range']
        self.assertEqual(speed['status'], 'conflicting')
        self.assertNotIn('value', speed)
        self.assertCountEqual([c['value']['max'] for c in speed['claims']], [3, 10])

    def test_detection_modes(self):
        c1001 = self.facts('SEN0623')
        self.assertEqual(c1001['vital_sign_range']['value']['max'], 1.5)
        c4002 = self.facts('SEN0691')
        self.assertEqual(c4002['static_detection_range']['status'], 'conflicting')
        self.assertEqual(c4002['gate_count_fine']['value']['max'], 25)
        self.assertEqual(c4002['gate_span_fine']['value']['max'], 4.9)
        self.assertEqual(c4002['vital_sign_measurement']['status'], 'unknown')

    def test_distance_sensor_reserved_rx(self):
        uart = self.query('interface', 'SEN0306', 'uart')
        self.assertEqual(uart['signals'], {'tx': 'TX'})

    def test_presence_module_outputs(self):
        ld2410 = self.query('pin', 'SEN0557', 'OUT')
        self.assertEqual(ld2410['direction'], 'output')
        self.assertEqual(self.facts('SEN0557')['general_detection_range']['value']['max'], 6)
        status = self.query('interface', 'SEN0395', 'status')
        self.assertEqual(status['signals'], {'gpio1': 'GPIO1', 'gpio2': 'GPIO2'})
        self.assertEqual(self.facts('SEN0395')['equivalent_transmit_power']['status'], 'conflicting')
