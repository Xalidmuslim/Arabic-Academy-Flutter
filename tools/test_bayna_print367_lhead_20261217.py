import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
class Print367LeftHead(unittest.TestCase):
    def get(self):
        return json.loads((ROOT/'assets/data/entries_bayna_print367_left_head_20261217.json').read_text())['entries']
    def test_exact_headwords_and_quran(self):
        items=self.get()
        self.assertEqual([x['arabic'] for x in items],[normalize('NFC',a) for a in ('هَجَعَ','هَجَمَ','هَجِيرَةٌ','هَجِينٌ','هَدَّ')])
        self.assertEqual(items[0]['source_provenance']['quran_reference'],'51:17')
        self.assertEqual(items[0]['example_evidence'],['printed_source_example','printed_quran_full_verse'])
    def test_print_and_other_authorities_are_separated(self):
        a,b,c,d,e=self.get()
        self.assertEqual(c['example_evidence'],['printed_source_example','printed_source_example'])
        self.assertTrue(all(x['source_provenance']['print_column']=='left' for x in (a,b,c,d,e)))
        self.assertIn('هُجَنَاءُ',d['grammar'][0])
        self.assertIn('هُجُنٌ',d['grammar'][0])
