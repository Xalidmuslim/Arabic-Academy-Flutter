import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
FILE='entries_bayna_print163_right_open_20261214.json'

class BaynaPrint163OpenTest(unittest.TestCase):
    def test_doubt_has_one_card_with_separate_printed_quran_example(self):
        self.assertIn(FILE,(D/'corpus_manifest.json').read_text())
        e,=json.loads((D/FILE).read_text())['entries']
        self.assertEqual(e['arabic'],'رَيْبٌ')
        self.assertEqual(e['source_provenance']['quran_reference'],'2:2')
        self.assertEqual(e['example_evidence'],['printed_source_example','printed_quran_excerpt'])
    def test_wind_anchor_and_verse_boundaries(self):
        d=json.loads((D/'entries.json').read_text())['entries']
        e=next(x for x in d if x['id']=='l1u10_037')
        self.assertEqual(e['source_provenance']['printed_page'],163)
        self.assertEqual(e['source_provenance']['quran_references'],['69:6','15:22'])
        self.assertEqual(e['source_provenance']['editorial_counterexample_reference'],'10:22')
        self.assertIn(normalize('NFC', 'لَيْسَ مُطَّرِدًا'),e['usage_note_ar'])
        self.assertNotIn('فَأَنْزَلْنَا',e['examples_ar'][2])
