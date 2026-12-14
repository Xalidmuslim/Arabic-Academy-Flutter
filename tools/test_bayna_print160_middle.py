import json
from pathlib import Path
import unittest

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
class BaynaPrint160RightMiddleTest(unittest.TestCase):
    def test_bow_and_prayer_unit_are_not_conflated(self):
        a=get('entries_bayna_print160_right_middle_20261214.json','bayna_print160_20261214_003')
        b=get('entries_bayna_textbook_v1u14_20261209.json','bayna_textbook_v1u14_023')
        self.assertEqual(a['source_provenance']['quran_reference'],'77:48')
        self.assertEqual(a['source_provenance']['printed_present'],'يَرْكَعُ')
        self.assertEqual(b['source_provenance']['printed_page'],160)
        self.assertEqual(b['book_reference']['printed_glossary_position'],23)
        self.assertTrue(b['meaning_ar'].startswith('وَحْدَةٌ'))
        self.assertTrue(all(x=='printed_source_educational_example_not_verbatim_hadith' for x in b['example_evidence'][:2]))
