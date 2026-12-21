import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']

class Print334LeftTail(unittest.TestCase):
    def test_suitable_is_a_headword_and_keeps_context(self):
        e, = read('entries_bayna_print334_left_tail_20261217.json')
        self.assertEqual(e['arabic'],'مُلَائِمٌ')
        self.assertEqual(e['example_evidence'],['printed_source_example']*2)
        self.assertIn(norm('غَيْرُ مُلَائِمَةٍ'),e['examples_ar'][1])

    def test_clothes_reference_and_preserved_textbook_examples(self):
        e = next(e for e in read('entries_bayna_textbook_v1u4_20261209.json') if e['id']=='bayna_textbook_v1u4_033')
        self.assertEqual(e['source_provenance']['cross_reference'],'مَلْبَسٌ')
        self.assertEqual(e['source_provenance']['printed_page'],334)
        self.assertEqual(e['example_evidence'][:2],['editorial_example_i3rab_reviewed']*2)
        self.assertNotIn('printed_source_example', e['example_evidence'])
        self.assertEqual(len(e['example_evidence']), len(e['examples_ar']))
        self.assertTrue(e['book_references'])
