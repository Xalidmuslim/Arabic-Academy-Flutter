import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint156RightMiddleLowerTest(unittest.TestCase):
    def test_existing_verb_distinguishes_record_and_observe(self):
        for file, ident in [('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_058'),
                            ('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_077')]:
            e=get(file,ident)
            self.assertEqual(e['source_provenance']['printed_masdar'],n('رَصْدًا'))
            self.assertEqual(e['examples_ar'][0],n('رَصَدَ الْمُدِيرُ حَرَكَاتِ طُلَّابِهِ.'))
            self.assertIn(n('اُرْصُدْ'),e['grammar'][0])
            self.assertTrue(any(n('سِجِلٍّ') in x for x in e['additional_meanings_ar']))

    def test_original_plural_variants_are_not_interchanged(self):
        rows=[
            ('entries_nouns_commerce_20261025.json','ind_noun_commerce_20261026_061','أَرْصِدَةٌ'),
            ('entries_daily_travel_20261025.json','editorial_daily_travel_20261025_005','أَرْصِفَةٌ'),
            ('entries_nouns_transport_20261025.json','ind_noun_transport_20261026_015','أَرْصِفَةٌ'),
            ('entries_bayna_print156_right_middle_lower_20261214.json','bayna_print156_20261214_005','رِصَانٌ'),
        ]
        for file, ident, form in rows:
            e=get(file,ident)
            self.assertEqual(e['source_provenance']['printed_plural'],form)
            self.assertEqual(e['source_provenance']['printed_page'],156)
            self.assertEqual(e['visual_verification']['pdf_page'],160)
            self.assertEqual(e['example_evidence'][0],'printed_source_example')
