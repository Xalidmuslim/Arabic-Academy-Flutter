import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print334LeftTop(unittest.TestCase):
    def test_standing_and_exact_yusuf_excerpt(self):
        e = read('entries_bayna_print334_left_top_20261217.json')[0]
        self.assertEqual(e['arabic'],'مَكِينٌ')
        self.assertEqual(e['source_provenance']['quran_reference'],'12:54')
        self.assertEqual(e['example_evidence'][0],'printed_quran_excerpt')
        self.assertEqual(e['examples_ar'][0],norm('إِنَّكَ الْيَوْمَ لَدَيْنَا مَكِينٌ أَمِينٌ'))

    def test_milla_and_milu_remain_distinct(self):
        e = next(e for e in read('entries_bayna_textbook_v4u02_20261211.json') if e['id']=='bayna_textbook_v4u02_063')
        self.assertEqual(e['source_provenance']['printed_page'],334)
        self.assertEqual(e['example_evidence'][:2],['printed_source_example']*2)
        x = read('entries_bayna_print334_left_top_20261217.json')[1]
        self.assertEqual(x['arabic'],'مِلْءٌ')
        self.assertIn('مَلْءٍ', x['grammar'][0])
        self.assertEqual(x['examples_ar'],['شَرِبْتُ مِلْءَ الْكَأْسِ عَصِيرًا.'])
