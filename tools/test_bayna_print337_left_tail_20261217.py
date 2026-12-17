import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print337LeftTail(unittest.TestCase):
    def test_exact_printed_quran_excerpt_and_three_new_heads(self):
        a,b,c = read('entries_bayna_print337_left_tail_20261217.json')
        self.assertEqual((a['arabic'],b['arabic'],c['arabic']),('مَمَاتٌ','مُمَازِحٌ','مُمْتَحَنٌ'))
        self.assertEqual(a['source_provenance']['quran_reference'],'17:75')
        self.assertEqual(a['examples_ar'][1],norm('إِذًا لَأَذَقْنَاكَ ضِعْفَ الْحَيَاةِ وَضِعْفَ الْمَمَاتِ'))
        self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt')
        self.assertIn('مُمْتَحِنٌ',c['usage_note_ar'])

    def test_existing_practice_and_excellent_ids(self):
        for f,key in [('entries_level3_01_02.json','l3u02_024'),('entries_bayna_textbook_v2u05_20261210.json','bayna_textbook_v2u05_058')]:
            e=get(f,key)
            self.assertEqual(e['source_provenance']['printed_page'],337)
            self.assertTrue(e['book_references'])
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
