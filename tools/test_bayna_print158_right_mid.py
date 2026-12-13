import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print158_right_mid_20261214.json'

def n(s):
    return normalize('NFC',s)

class BaynaPrint158RightMidTest(unittest.TestCase):
    def setUp(self):
        self.a,self.b=json.loads((ROOT/NEW).read_text())['entries']

    def test_dictionary_attribution_keeps_hadith_abridged_and_verse_bounded(self):
        a=self.a
        self.assertEqual(a['arabic'],'رَفَثَ')
        self.assertNotIn('لِلَّهِ',a['examples_ar'][1])
        self.assertEqual(a['example_evidence'][1],'printed_source_hadith_abridged_compared_with_canonical_witness')
        self.assertEqual(a['source_provenance']['hadith_parallel']['locator'],'Sahih al-Bukhari 1521')
        self.assertTrue(a['examples_ar'][2].endswith('نِسَائِكُمْ'))
        self.assertIn(f'assets/data/{NEW}',(ROOT/'corpus_manifest.json').read_text())

    def test_rafada_print_variant_is_not_the_quranic_noun(self):
        b=self.b
        self.assertEqual(b['arabic'],'رَفَدَ')
        self.assertEqual(b['source_provenance']['printed_masdars'],['رَفْدًا','رِفَادَةً'])
        self.assertIn('رِفْدًا',b['grammar'][0])
        self.assertTrue(b['examples_ar'][1].endswith(n('بِئْسَ الرِّفْدُ الْمَرْفُودُ')))
