import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print335LeftTail(unittest.TestCase):
    def test_scoped_cross_references_and_four_new_heads(self):
        names = [norm(s) for s in ['مُلَّاكٌ','مُلَاكَمَةٌ','مَلَامِحُ','مَلَايِينُ']]
        rows = {e['arabic']:e for e in read('entries_bayna_print335_left_tail_20261217.json')}
        self.assertEqual(list(rows),names)
        for word,target in zip((names[0],names[2],names[3]),('مَالِكٌ','مَلْمَحٌ','مِلْيُونٌ')):
            self.assertEqual(rows[word]['source_provenance']['cross_reference'], target)
        self.assertIn('لَمْحَةً', rows['مَلَامِحُ']['grammar'][0])
        self.assertEqual(rows['مُلَاكَمَةٌ']['example_evidence'],['editorial_example_i3rab_reviewed'])

    def test_playgrounds_and_clothing_keep_textbook_data(self):
        stadium = get('entries_bayna_textbook_v4u05_20261211.json','bayna_textbook_v4u05_044')
        self.assertTrue(stadium['book_references'])
        self.assertEqual(stadium['source_provenance']['cross_reference'],'مَلْعَبٌ')
        clothes = get('entries_bayna_textbook_v2u10_20261210.json','bayna_textbook_v2u10_047')
        self.assertEqual(clothes['source_provenance']['printed_page'],335)
        self.assertTrue(clothes['book_references'])
        self.assertEqual(clothes['example_evidence'],['printed_source_example']*2+['editorial_example_i3rab_reviewed']*2)
