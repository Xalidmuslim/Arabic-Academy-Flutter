import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(s):
    return normalize('NFC',s)
class BaynaPrint159TurnTest(unittest.TestCase):
    def test_existing_adjective_separates_three_printed_senses(self):
        e=get('entries_adjectives_character_20261025.json','ind_adjective_character_20261025_044')
        self.assertTrue(e['meaning_ar'].startswith(n('لَيِّنُ')))
        p=e['source_provenance']
        self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column'],p['continuation_print_column']),(159,163,'right','left'))
        self.assertEqual(p['printed_plural_by_sense'],{'3':[n('أَرِقَّاءُ')]})
        self.assertIn('رَقِيقَ الْجِسْمِ',e['examples_ar'][0])
        self.assertTrue(all(x=='printed_source_educational_example_not_verbatim_hadith' for x in e['example_evidence'][:3]))

    def test_rukkab_norm_is_separate_from_printed_cross_reference(self):
        e=get('entries_bayna_print159_left_open_20261214.json','bayna_print159_20261214_007')
        self.assertEqual(e['arabic'],n('رُكَّابٌ'))
        p=e['source_provenance']
        self.assertEqual(p['printed_page'],159)
        self.assertEqual(p['cross_reference'],'رَاكِبٌ')
        self.assertNotEqual(p['printed_headword'],e['arabic'])
        self.assertEqual(e['visual_verification']['headword_shadda_status'],'not_distinct_in_scan_editorial_form_confirmed')
