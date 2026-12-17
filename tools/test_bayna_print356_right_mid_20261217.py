import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==k)
def n(s): return u.normalize('NFC',s)
class Print356RightMiddle(unittest.TestCase):
    def test_intransitive_preserves_textbook_id_and_quran_excerpt(self):
        a=row('entries_bayna_textbook_v2u07_20261210.json','bayna_textbook_v2u07_051')
        self.assertIn(n('نَشَأَ نَشْأَةً طَيِّبَةً.'),a['examples_ar'])
        self.assertEqual(a['examples_ar'][2],n('وَلَقَدْ عَلِمْتُمُ النَّشْأَةَ الْأُولَى'))
        self.assertEqual(a['example_evidence'][2],'printed_quran_excerpt')
        self.assertTrue(a['book_references'])
    def test_development_noun_points_to_intransitive_not_causative(self):
        b=row('entries_bayna_textbook_v4u07_20261211.json','bayna_textbook_v4u07_032')
        self.assertEqual(b['source_provenance']['cross_reference'],n('نَشَأَ'))
        self.assertTrue(b['book_references'])
        self.assertTrue(all(x=='editorial_example_i3rab_reviewed' for x in b['example_evidence']))
