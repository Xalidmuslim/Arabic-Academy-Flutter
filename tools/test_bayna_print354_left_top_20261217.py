import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print354LeftTop(unittest.TestCase):
    def test_extract_keeps_both_identical_ayah_occurrences(self):
        e,=rows('entries_bayna_print354_left_top_20261217.json')
        self.assertEqual(e['arabic'],n('نَزَعَ'))
        self.assertEqual(e['source_provenance']['quran_references'],['7:108','26:33'])
        self.assertEqual(e['examples_ar'][0],n('نَزَعْتُ الْمِسْمَارَ مِنَ الْخَشَبَةِ.'))
        self.assertEqual(e['example_evidence'][2],'printed_quran_full_verse')
    def test_existing_tendency_and_bleeding_keep_original_ids(self):
        b=next(e for e in rows('entries.json') if e['id']=='l1u15_028')
        a=next(e for e in rows('entries_bayna_textbook_v4u14_20261212.json') if e['id']=='bayna_textbook_v4u14_033')
        self.assertEqual(b['example_evidence'][0],'printed_source_example')
        self.assertIn(n('نَزَفَ الْجُرْحُ قَلِيلًا.'),b['examples_ar'])
        self.assertTrue(b['book_references'])
        self.assertIn(n('نَزَعَاتٌ حَدِيثَةٌ'),a['examples_ar'][1])
