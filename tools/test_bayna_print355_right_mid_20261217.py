import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print355RightMiddle(unittest.TestCase):
    def test_attribution_verb_keeps_printed_vowels_and_examples(self):
        e,=rows('entries_bayna_print355_right_mid_20261217.json')
        self.assertEqual(e['arabic'],n('نَسَبَ'))
        self.assertIn(n('يَنْسُبُ'),e['grammar'][0])
        self.assertIn(n('«نَسَبٌ» بِفَتْحِ السِّينِ'),e['grammar'][0])
        self.assertEqual(e['example_evidence'],['printed_source_example']*3)
        self.assertIn(n('وَكَالَةُ الْأَنْبَاءِ الْخَبَرَ إِلَى الْوَزِيرِ'),e['examples_ar'][2])
    def test_genealogy_aliases_and_suppletive_plural_preserve_ids(self):
        a=next(e for e in rows('entries_bayna_textbook_v2u03_20261210.json') if e['id']=='bayna_textbook_v2u03_067')
        self.assertEqual(a['source_provenance']['cross_reference'],n('امْرَأَةٌ'))
        self.assertTrue(a['book_references'])
        for f,k in [('entries_nouns_community_20261025.json','ind_noun_community_20261026_014'),('entries_level3_09_10.json','l3u09_017')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['arabic'],n('نَسَبٌ'))
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
            self.assertIn('https://sunnah.com/muslim:2490',e['sources'])
