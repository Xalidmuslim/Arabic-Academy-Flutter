import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint157LeftTopTest(unittest.TestCase):
    def test_existing_verb_distinguishes_opposing_prepositions(self):
        a=get('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_050')
        self.assertIn('رَغِبَ فِي',a['additional_meanings_ar'][0])
        self.assertIn('رَغِبَ عَنِ',a['additional_meanings_ar'][1])
        self.assertEqual(a['source_provenance']['quran_reference'],'2:130')
        self.assertTrue(a['examples_ar'][1].endswith(n('مَنْ سَفِهَ نَفْسَهُ')))

    def test_existing_textbook_cards_preserve_position_and_printed_examples(self):
        a=get('entries_bayna_textbook_v2u11_20261210.json','bayna_textbook_v2u11_030')
        b=get('entries_bayna_textbook_v4u14_20261212.json','bayna_textbook_v4u14_019')
        self.assertEqual(a['book_references'][0]['printed_glossary_position'],30)
        self.assertEqual(b['book_references'][0]['printed_glossary_position'],19)
        self.assertEqual(a['example_evidence'][0],'printed_source_example')
        self.assertEqual(b['source_provenance']['quran_reference'],'2:35')
        self.assertTrue(b['examples_ar'][1].endswith(n('حَيْثُ شِئْتُمَا')))
