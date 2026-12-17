import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print338LeftTail(unittest.TestCase):
    def test_three_new_participles_and_context(self):
        rows=read('entries_bayna_print338_left_tail_20261217.json')
        self.assertEqual([e['arabic'] for e in rows],list(map(norm,['مَمْنُوعٌ','مَمْنُونٌ','مُمَهَّدٌ'])))
        self.assertEqual(rows[1]['examples_ar'],['أَنَا مَمْنُونٌ لِمُسَاعَدَتِكَ.'])
        self.assertIn('مَسْمُوحٌ بِهِ',rows[0]['antonyms'])

    def test_man_and_min_not_merged_and_condition_on_next_page(self):
        db={e['id']:e for e in read('entries.json')}
        man=db['l1u4_027']; mi=db['l1u4_032']
        self.assertEqual((man['arabic'],mi['arabic']),('مَنْ','مِنْ'))
        self.assertEqual(man['source_provenance']['example_continuation_pdf_page'],342)
        self.assertEqual(man['examples_ar'][:3],list(map(norm,['مَنْ فَعَلَ هَذَا؟','شَكَرْتُ مَنْ سَاعَدَنِي.','مَنْ سَارَ عَلَى الدَّرْبِ وَصَلَ.'])))
