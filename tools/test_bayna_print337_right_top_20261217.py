import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print337RightTop(unittest.TestCase):
    def test_exact_printed_heads_and_quran_excerpt(self):
        rows = read('entries_bayna_print337_right_top_20261217.json')
        self.assertEqual([e['arabic'] for e in rows],['مَلَكُوتٌ','مَلْمَحٌ','مَلْمُوسٌ','مَلْهًى'])
        self.assertEqual(rows[0]['source_provenance']['quran_reference'],'7:185')
        self.assertEqual(rows[0]['examples_ar'][1],norm('أَوَلَمْ يَنْظُرُوا فِي مَلَكُوتِ السَّمَاوَاتِ وَالْأَرْضِ'))
        self.assertEqual(rows[0]['example_evidence'][1],'printed_quran_excerpt')
    def test_malamih_reciprocal_and_maha_forms(self):
        rows=read('entries_bayna_print337_right_top_20261217.json')
        self.assertIn('مَلَامِحُ',rows[1]['grammar'][0])
        self.assertIn('مَلَاهٍ',rows[3]['grammar'][0])
        self.assertIn(norm('مَلَاهِي الصِّغَارِ'),rows[3]['examples_ar'][0])
