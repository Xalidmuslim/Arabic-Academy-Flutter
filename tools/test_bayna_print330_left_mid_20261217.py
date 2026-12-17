import json
import unittest
import unicodedata as u
from pathlib import Path
F=Path('assets/data/entries_bayna_print330_left_mid_20261217.json')
class Print330LeftMid(unittest.TestCase):
    def test_four_printed_entries_are_distinct(self):
        rows=json.loads(F.read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],['مَقَاصِفُ','مُقَاطَعَةٌ','مَقَاعِدُ','مَقَالٌ'])
        self.assertEqual({rows[i]['source_provenance']['cross_reference'] for i in [0,2]},{'مَقْصَفٌ','مَقْعَدٌ'})
        self.assertEqual(rows[1]['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
        self.assertIn('عِشْرِينَ مُقَاطَعَةً',rows[1]['examples_ar'][0])
        self.assertEqual(rows[3]['example_evidence'],['printed_source_example']*3)
        self.assertIn('الْمَقَالَةِ',rows[3]['examples_ar'][1])
