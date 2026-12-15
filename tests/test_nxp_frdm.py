# SPDX-FileCopyrightText: 2026 Michael Garcia and contributors
# SPDX-License-Identifier: MPL-2.0
"""NXP FRDM inventory, provenance, partial pin maps and manufacturer conflicts."""
import json
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class FrdmTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.boards = {}
        for path in (ROOT / 'hardware/controllers/nxp').glob('frdm_*/definition.yml'):
            doc = yaml.safe_load(path.read_text(encoding='utf-8'))
            cls.boards[doc['id']] = doc
            if doc != json.loads(path.with_suffix('.json').read_text(encoding='utf-8')):
                raise AssertionError(path)

    def test_inventory_and_provenance(self):
        ids = json.loads((ROOT / 'tests/frdm_ids.json').read_text(encoding='utf-8'))
        self.assertEqual(len(self.boards), 27)
        self.assertEqual(sorted(self.boards), ids)
        for key, doc in self.boards.items():
            board = key.split('/')[1].upper()
            self.assertEqual(doc['kind'], 'board')
            self.assertEqual(doc['manufacturer']['name'], 'NXP')
            self.assertTrue(doc['sources']['product']['url'].endswith('/' + board))
            self.assertTrue(doc['sources']['manual']['revision'])
            self.assertRegex(doc['sources']['routing']['url'], r'/blob/[0-9a-f]{40}/')
            self.assertEqual(doc['verification']['status'], 'not_verified')
            self.assertIn('Partial', doc['constraints']['coverage']['rule'])
            self.assertEqual(doc['interfaces']['console']['signals'], {'RX': 'UART_RX', 'TX': 'UART_TX'})
            self.assertNotEqual(doc['pins']['UART_RX']['maps_to'], doc['pins']['UART_TX']['maps_to'])

    def test_routing_examples(self):
        board = self.boards['nxp/frdm-mcxn947']
        self.assertEqual(board['board']['processors']['target']['model'], 'MCXN947VDF')
        self.assertEqual(board['pins']['J3_1']['maps_to'], 'PIO2_0')
        self.assertEqual(board['pins']['UART_RX']['maps_to'], 'PIO1_8')
        self.assertEqual(board['pins']['UART_TX']['maps_to'], 'PIO1_9')
        self.assertEqual(self.boards['nxp/frdm-mcxc041']['pins']['UART_TX']['maps_to'], 'PTB1')
        self.assertEqual(self.boards['nxp/frdm-imx8mplus']['pins']['UART_RX']['maps_to'],
                         'MX8MP_IOMUXC_UART2_RXD')

    def test_device_specific_memory_and_conflicts(self):
        for model, fact in [('imx91s', 'storage_medium'), ('imxrt1186', 'hyperram_capacity'),
                            ('mcxc242', 'memory_comparison')]:
            conflict = self.boards['nxp/frdm-' + model]['facts'][fact]
            self.assertEqual(conflict['status'], 'conflicting')
            self.assertEqual(len(conflict['claims']), 2)
        self.assertNotIn('emmc', self.boards['nxp/frdm-imx91s']['facts'])
        self.assertEqual(self.boards['nxp/frdm-mcxc242']['facts']['application_ram']['value']['value'], 16)
