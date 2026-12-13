import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
NEW='entries_bayna_print158_right_end_20261214.json'

class BaynaPrint158RightEndTest(unittest.TestCase):
    def test_nominal_cross_reference_with_no_phantom_printed_example(self):
        rows=json.loads((ROOT/NEW).read_text())['entries']
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]['arabic'],'رَفْعٌ')
        self.assertEqual(rows[0]['source_provenance']['cross_reference'],'رَفَعَ')
        self.assertEqual(rows[0]['example_evidence'],['editorial_example_i3rab_reviewed'])

    def test_existing_verb_preserves_both_original_quote_boundaries(self):
        inrows=json.loads((ROOT/'entries_verbs_home_20261025.json').read_text())['entries']
        e=next(x for x in inrows if x['id']=='editorial_verbs_home_20261025_059')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'],23)
        self.assertTrue(e['examples_ar'][0].endswith('مِنَ الْبَيْتِ'))
        self.assertNotIn('وَإِسْمَاعِيلُ',e['examples_ar'][0])
        self.assertTrue(e['examples_ar'][1].endswith('مِنْكُمْ'))
        self.assertEqual([x['reference'] for x in e['source_provenance']['quran_excerpts']],['2:127','58:11'])
        self.assertIn(f'assets/data/{NEW}',(ROOT/'corpus_manifest.json').read_text())
