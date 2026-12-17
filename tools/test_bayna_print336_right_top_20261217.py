import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print336RightTop(unittest.TestCase):
    def test_scoped_heads_and_full_verse(self):
        e,x,y = read('entries_bayna_print336_right_top_20261217.json')
        self.assertEqual((e['arabic'],x['arabic'],y['arabic']),tuple(map(norm,['مِلَّةٌ','مُلْتَهِبٌ','مَلَّحَ'])))
        self.assertEqual(e['source_provenance']['quran_reference'],'2:135')
        self.assertEqual(e['example_evidence'][2],'printed_quran_full_verse')
        self.assertTrue(e['examples_ar'][2].endswith('وَمَا كَانَ مِنَ الْمُشْرِكِينَ'))
        self.assertIn(norm('قَابِلَةٌ لِلِاشْتِعَالِ'),x['usage_note_ar'])

    def test_older_salt_id_and_books_preserved(self):
        row = next(e for e in read('entries.json') if e['id']=='l1u9_023')
        self.assertEqual(row['source_provenance']['printed_page'],336)
        self.assertEqual(row['examples_ar'][0],'ضَعْ قَلِيلًا مِنَ الْمِلْحِ فِي طَعَامِكَ.')
        self.assertTrue(row['book_references'])
