import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print355LeftMiddle(unittest.TestCase):
    def test_worship_verb_and_noun_are_distinct(self):
        a,b,c=rows('entries_bayna_print355_left_mid_20261217.json')
        self.assertEqual([a['arabic'],b['arabic'],c['arabic']],list(map(n,['نَسَكَ','نُسُكٌ','نَسْلٌ'])))
        self.assertIn(n('يَنْسُكُ'),a['grammar'][0])
        self.assertEqual(b['source_provenance']['quran_references'],['6:162','2:196'])
        self.assertEqual(b['example_evidence'],['printed_quran_full_verse','printed_quran_excerpt'])
        self.assertIn(n('فَفِدْيَةٌ مِنْ صِيَامٍ'),b['examples_ar'][1])
    def test_lineage_example_is_not_mislabeled_as_hadith_quote(self):
        c=rows('entries_bayna_print355_left_mid_20261217.json')[-1]
        self.assertIn('https://sunnah.com/muslim:2276',c['sources'])
        self.assertEqual(c['example_evidence'],['printed_source_example','editorial_example_i3rab_reviewed'])
        self.assertIn(n('إِسْمَاعِيلَ'),c['examples_ar'][0])
