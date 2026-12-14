import json
from pathlib import Path
import unittest

D=Path('assets/data')
FILE='entries_bayna_print165_right_open_20261214.json'

class BaynaPrint165OpenTest(unittest.TestCase):
    def test_butter_is_not_foam_and_raisin_has_unit_form(self):
        self.assertIn(FILE,(D/'corpus_manifest.json').read_text())
        a,b,c=json.loads((D/FILE).read_text())['entries']
        self.assertEqual((a['arabic'],b['arabic'],c['arabic']),('زُبْدٌ','زَبِيبٌ','زُبْيَةٌ'))
        self.assertIn('زَبَدٌ',a['usage_note_ar'])
        self.assertTrue(any('زَبِيبَةٌ' in x for x in b['grammar']))
        self.assertEqual(c['source_provenance']['printed_plurals'],['زُبًى'])
        self.assertTrue(any('تَجَاوَزَ حَدَّهُ' in x for x in [c['usage_note_ar']]))
        for row in (a,b,c):
            self.assertEqual(row['source_provenance']['pdf_page'],169)
