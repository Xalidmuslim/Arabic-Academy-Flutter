import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print356LeftTop(unittest.TestCase):
    def test_drying_verbs_have_distinct_vowels_and_transitivity(self):
        a,b=rows('entries_bayna_print356_left_top_20261217.json')
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَشِفَ','نَشَّفَ'])))
        self.assertEqual(a['examples_ar'][0],n('لَمْ يَنْشَفِ الثَّوْبُ الْمُبْتَلُّ.'))
        self.assertIn(n('لَازِمٌ'),a['grammar'][0])
        self.assertIn(n('مُتَعَدٍّ'),b['grammar'][0])
        self.assertIn(n('بِالْمِنْدِيلِ'),b['examples_ar'][0])
    def test_publication_cross_reference_and_active_verb_keep_ids(self):
        for f,k in [('entries_level4_draft_03_04.json','l4draft03_028'),('entries_nouns_education_20261025.json','ind_noun_education_20261025_108')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['source_provenance']['cross_reference'],n('نَشَرَ'))
            self.assertEqual(e['example_evidence'],['editorial_example_i3rab_reviewed'])
        a=next(e for e in rows('entries_bayna_textbook_v2u14_20261210.json') if e['id']=='bayna_textbook_v2u14_056')
        self.assertIn(n('رَفْعِ رَوَاتِبِهِمْ'),a['examples_ar'][1])
        self.assertTrue(a['book_references'])
