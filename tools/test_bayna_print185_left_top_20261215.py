import json
import unittest
import unicodedata
from pathlib import Path


class Print185LeftTopTest(unittest.TestCase):
    def test_exact_printed_forms(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print185_left_top_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        control, controlnoun, sword, especially, swords, floods = json.loads((d/f).read_text())['entries']
        self.assertEqual(control['arabic'], n('سَيْطَرَ'))
        self.assertEqual(controlnoun['source_provenance']['cross_reference'], n('سَيْطَرَ'))
        self.assertEqual(sword['arabic'], n('سَيْفٌ'))
        self.assertEqual(sword['example_evidence'][0], 'printed_source_example_historical_report')
        self.assertEqual(especially['example_evidence'][0], 'printed_source_example_nasb_verified')
        self.assertIn(n('الْأَصْغَرَ مِنْهُمْ'), especially['examples_ar'][0])
        self.assertEqual(especially['source_provenance']['witness_final_case'], 'fatha_on_final_ra_in_both_scans')
        self.assertIn(n('الْعِنَبِ'), especially['examples_ar'][1])
        self.assertEqual(swords['source_provenance']['cross_reference'], n('سَيْفٌ'))
        self.assertEqual(floods['source_provenance']['cross_reference'], n('سَيْلٌ'))
        flood = next(r for r in json.loads((d/'entries_nouns_environment_20261025.json').read_text())['entries'] if r['id']=='ind_noun_environment_20261026_019')
        self.assertEqual(flood['source_provenance']['quran_reference'], '34:16')
        self.assertEqual(flood['examples_ar'][1], n('فَأَرْسَلْنَا عَلَيْهِمْ سَيْلَ الْعَرِمِ'))
