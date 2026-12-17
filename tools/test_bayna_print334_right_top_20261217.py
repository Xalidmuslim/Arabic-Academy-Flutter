import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print334RightTop(unittest.TestCase):
    def setUp(self):
        self.rows = {e['arabic']: e for e in read('entries_bayna_print334_right_top_20261217.json')}

    def test_new_heads_and_scoped_print_page(self):
        self.assertEqual(list(self.rows), [norm(s) for s in ['مَكْشُوفٌ', 'مَكْفُولٌ', 'مُكَلَّفٌ']])
        for e in self.rows.values():
            p = e['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']), (334,337,'right'))
            self.assertEqual(e['book_references'],[])
        self.assertIn(norm('مَكْفُولِي'), self.rows['مَكْفُولٌ']['examples_ar'][0])
        self.assertIn(norm('مُكْلِفٌ'), self.rows[norm('مُكَلَّفٌ')]['usage_note_ar'])

    def test_existing_textbook_frowning_and_dark_senses(self):
        e = next(e for e in read('entries_bayna_textbook_v3u15_20261208.json') if e['id']=='bayna_textbook_v3u15_043')
        self.assertEqual(e['source_provenance']['printed_page'],334)
        self.assertIn(norm('اِكْفِهْرَارًا'),e['grammar'][0])
        self.assertTrue(any(norm('شَدِيدُ الظَّلَامِ') in s for s in e['additional_meanings_ar']))
        self.assertEqual(e['example_evidence'], ['printed_source_example']*2+['editorial_example_i3rab_reviewed']*2)
