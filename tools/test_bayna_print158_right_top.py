import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print158_right_top_20261214.json'

class BaynaPrint158RightTopTest(unittest.TestCase):
    def setUp(self):
        self.entries=json.loads((ROOT/NEW).read_text())['entries']

    def test_fragment_does_not_add_verse_intro_and_has_both_witnesses(self):
        a=self.entries[0]
        self.assertEqual(a['arabic'],'رُفَاتٌ')
        self.assertEqual(a['source_provenance']['quran_matching_passages'],['17:49','17:98'])
        self.assertTrue(a['examples_ar'][1].startswith(normalize('NFC','أَإِذَا كُنَّا عِظَامًا')))
        self.assertTrue(a['examples_ar'][1].endswith('خَلْقًا جَدِيدًا'))
        self.assertNotIn('وَقَالُوا',a['examples_ar'][1])

    def test_plural_cross_reference_and_printed_variants_do_not_create_duplicates(self):
        self.assertEqual([x['arabic'] for x in self.entries],['رُفَاتٌ','رِفَاقٌ','رَفَاهِيَةٌ'])
        self.assertEqual(self.entries[1]['source_provenance']['cross_reference'],'رَفِيقٌ')
        self.assertEqual(self.entries[1]['source_provenance']['printed_headword_variants'],['رِفَاقٌ','رُفَقَاءُ'])
        self.assertEqual(self.entries[2]['source_provenance']['printed_variant'],'رَفَاهَةٌ')
        self.assertEqual(self.entries[2]['example_evidence'],['printed_source_example'])
        self.assertIn(f'assets/data/{NEW}',(ROOT/'corpus_manifest.json').read_text())
