import json
from pathlib import Path
import unittest

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
class BaynaPrint160RightOpenTest(unittest.TestCase):
    def test_running_header_counts_once_and_verb_has_no_shadda(self):
        e=get('entries_bayna_print160_right_open_20261214.json','bayna_print160_20261214_001')
        self.assertEqual(e['arabic'],'رَكَزَ')
        p=e['source_provenance']
        self.assertTrue(p['running_header_same_word_not_separate_entry'])
        self.assertEqual((p['printed_page'],p['pdf_page'],p['printed_present']),(160,164,'يَرْكُزُ'))
    def test_existing_running_card_separates_three_printed_senses_and_verses(self):
        e=get('entries_verbs_nature_20261025.json','editorial_verbs_nature_20261025_003')
        p=e['source_provenance']
        self.assertEqual(p['printed_sense_count'],3)
        self.assertEqual(p['quran_references'],['38:42','21:12'])
        self.assertEqual(e['examples_ar'][2],'إِذَا هُمْ مِنْهَا يَرْكُضُونَ')
        self.assertNotIn('فَلَمَّا',e['examples_ar'][2])
