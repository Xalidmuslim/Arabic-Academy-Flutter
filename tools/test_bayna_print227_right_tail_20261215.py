"""Printed p. 227, lower three heads of the right column."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
class Print227TailTest(unittest.TestCase):
    def test_exact_print_and_scoped_relations(self):
        chunk='entries_bayna_print227_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(227,232,'right'))
        a,b,c=obj['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['عَبِقٌ','عَبْقَرِيٌّ','عُبُودِيَّةٌ'])))
        self.assertIn(n('عَبَقٌ'),a['usage_note_ar'])
        self.assertIn(n('عَبَاقِرَةٌ'),b['grammar'][0])
        self.assertIn(n('فَقَطْ'),c['antonyms'][0])
        self.assertEqual(c['example_evidence'],['editorial_example_i3rab_reviewed'])
