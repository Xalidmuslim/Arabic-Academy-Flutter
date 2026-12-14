import json
from pathlib import Path
import unittest

D=Path('assets/data')
class BaynaPrint161MidTest(unittest.TestCase):
    def test_proverb_and_verb_keep_printed_provenance(self):
        a,c=json.loads((D/'entries_bayna_print161_right_middle_20261214.json').read_text())['entries']
        self.assertEqual((a['arabic'],c['arabic']),('رَمْضَاءُ','رَمَقَ'))
        self.assertTrue(a['source_provenance']['printed_proverb_verified'])
        self.assertEqual(c['source_provenance']['printed_present'],'يَرْمُقُ')
    def test_ramadan_keeps_existing_reference_and_verse_boundary(self):
        e=next(e for e in json.loads((D/'entries.json').read_text())['entries'] if e['id']=='l1u7_031')
        self.assertEqual(e['source_provenance']['quran_reference'],'2:185')
        self.assertTrue(e['examples_ar'][0].endswith('الْقُرْآنُ'))
        self.assertTrue(any(r.get('printed_glossary_position')==19 for r in e['book_references']))
