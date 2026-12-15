"""Printed p. 224 left: new lexical forms with preserved lesson IDs."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)
class Print224LeftTest(unittest.TestCase):
    def test_exact_printed_heads_and_adjacent_homographs(self):
        chunk='entries_bayna_print224_left_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(224,229,'left'))
        want=['عَازَ','عَازِمٌ','عَاشَرَ','عَاشُورَاءُ']
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,want)))
        self.assertEqual([x['id'] for x in obj['entries']],[f'bayna_print224_20261215_{j}' for j in range(324,328)])
        self.assertEqual(obj['entries'][2]['examples_ar'][1],n('وَعَاشِرُوهُنَّ بِالْمَعْرُوفِ'))
        self.assertIn(n('عَاشُورَاءَ'),obj['entries'][3]['examples_ar'][0])
        ordinal=row('entries_bayna_textbook_v1u6_20261209.json','bayna_textbook_v1u6_020')
        self.assertEqual(ordinal['arabic'],n('عَاشِرٌ'))
        self.assertTrue(ordinal['book_references'])
        storm=row('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_008')
        self.assertIn(n('عَاصِفَةٌ رَعْدِيَّةٌ'),storm['examples_ar'][0])
        capital=row('entries.json','l1u16_005')
        self.assertTrue(capital['book_references'])
        self.assertEqual(capital['source_provenance']['print_column'],'left')
