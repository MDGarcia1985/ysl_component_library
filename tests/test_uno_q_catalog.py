# SPDX-FileCopyrightText: 2026 Michael Garcia and contributors
# SPDX-License-Identifier: MPL-2.0

"""File: tests/test_uno_q_catalog.py
Purpose: Check SKU, connector and electrical data against Arduino UNO Q §§2 and 9.
Author: Codex. Contact: Pending confirmation. License: MPL-2.0.
Related decision: DEV-2026-12-14-001.
"""

import json
from pathlib import Path
import unittest

import yaml


BOARD = Path(__file__).resolve().parents[1] / 'hardware/controllers/arduino/uno_q'


class UnoQCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.board = yaml.safe_load((BOARD / 'definition.yml').read_text(encoding='utf-8'))
        cls.pins = cls.board['pins']

    def test_variants_and_mirror(self):
        self.assertEqual(self.board, json.loads((BOARD / 'definition.json').read_text(encoding='utf-8')))
        self.assertEqual(self.board['id'], 'arduino/uno-q')
        for sku, ram, emmc in [('ABX00162', 2, 16), ('ABX00173', 4, 32)]:
            facts = self.board['variants'][sku]['facts']
            for key, size in [('ram', ram), ('emmc', emmc)]:
                quantity = facts[key]['value']
                self.assertEqual((quantity['value'], quantity['unit']), (size, 'GB'))
        self.assertEqual(self.board['facts']['dram_type']['value'], 'LPDDR4X')
        self.assertEqual(self.board['onboard_components']['PMIC1']['model'], 'Qualcomm PM4125')

    def test_complete_connector_coordinates(self):
        sizes = {'JMISC': 60, 'JMEDIA': 60, 'JCTL': 10, 'JSPI': 6,
                 'QWIIC': 4, 'JDIGITAL': 18, 'JANALOG': 14}
        expected = {(c, i) for c, n in sizes.items() for i in range(1, n + 1)}
        locations = [p['location'] for p in self.pins.values()]
        self.assertEqual(len(locations), len(expected))
        self.assertEqual({(p['connector'], p['position']) for p in locations}, expected)
        for c, n in sizes.items():
            self.assertEqual(self.board['connectors'][c]['positions'], n)

    def test_routes_and_aliases(self):
        for i, pad in enumerate('PA4 PA5 PA6 PA7 PC1 PC0'.split()):
            pin = self.pins[f'A{i}']
            self.assertIn(f'D{i+14}', pin['aliases'])
            self.assertEqual(pin['maps_to'], pad)
        for key, pad in [('D20', 'PB11'), ('QWIIC_SDA', 'PD13'), ('MCU_I2C4_SDA', 'PF15'),
                         ('D12', 'PB14'), ('JSPI_MISO', 'PC2'), ('D3', 'PB0')]:
            self.assertEqual(self.pins[key]['maps_to'], pad)
        self.assertEqual(self.pins['JSPI_RESET']['shared_with'], 'RESET')
        self.assertEqual({k for k, p in self.pins.items() if 'pwm' in p.get('capabilities', [])},
                         {'D3', 'D5', 'D6', 'D9', 'D10', 'D11'})
        for group in ('display', 'spi2'):
            self.assertEqual(self.board['resource_conflicts'][group]['policy'], 'at_most_one_active')

    def test_voltage_exceptions(self):
        for key in ('D3', 'A0', 'A1'):
            self.assertIs(self.pins[key]['facts']['five_volt_tolerant']['value'], False)
        self.assertEqual(self.pins['JMISC_57']['direction'], 'unspecified')
        conflict = self.board['constraints']['jmisc_1v8']['facts']['direction']
        self.assertEqual(conflict['status'], 'conflicting')
        self.assertEqual({c['value'] for c in conflict['claims']}, {'input', 'output'})
