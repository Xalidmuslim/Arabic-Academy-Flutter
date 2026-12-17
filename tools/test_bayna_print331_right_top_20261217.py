import json
import unittest
import unicodedata as u
from pathlib import Path
D=Path('assets/data')
def read(p):
    data=json.loads((D/p).read_text())
    return data['entries'] if isinstance(data,dict) and 'entries' in data else data
def find(p,k):
    return next(x for x in read(p) if x['id']==k)
class Print331RightTop(unittest.TestCase):
    def test_plural_and_occupation_grammar(self):
        a,b=read('entries_bayna_print331_right_top_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مُقَاوَمَةٌ','مَقَايِيسُ'))
        self.assertIn(u.normalize('NFC','مُحْتَلٍّ'),a['examples_ar'][1])
        self.assertEqual(b['source_provenance']['cross_reference'],'مِقْيَاسٌ')
        x=find('entries_adjectives_material_20261025.json','ind_adjective_material_20261025_091')
        self.assertEqual(x['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
    def test_cemetery_has_distinct_hadith_and_quran_evidence(self):
        x=find('entries_bayna_textbook_v3u03_20261210.json','bayna_textbook_v3u03_039')
        self.assertTrue(x['book_references'])
        self.assertEqual(x['example_evidence'][1:3],['printed_hadith_variant_muslim_780','printed_quran_full_two_verses'])
        self.assertIn('https://sunnah.com/muslim:780',x['sources'])
        self.assertEqual(x['source_provenance']['hadith_variant'],{'print':'يُقْرَأُ','comparison_muslim_780':'تُقْرَأُ'})
        self.assertTrue(x['examples_ar'][2].endswith('زُرْتُمُ الْمَقَابِرَ'))
