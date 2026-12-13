import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint156LeftTopTest(unittest.TestCase):
    def test_partial_quran_example_and_verb_are_distinguished(self):
        e=get('entries_bayna_textbook_v3u16_20261208.json','bayna_textbook_v3u16_031')
        p=e['source_provenance']
        self.assertEqual(p['print_column'],'left')
        self.assertEqual(p['printed_present'],'يَرْضَعُ')
        self.assertEqual(p['quran_reference'],'65:6')
        self.assertEqual(e['examples_ar'][1],n('وَإِنْ تَعَاسَرْتُمْ فَسَتُرْضِعُ لَهُ أُخْرَىٰ'))
        self.assertEqual(e['example_evidence'][1],'printed_source_quran_excerpt_independently_verified')
        self.assertEqual(e['book_references'][0]['printed_glossary_position'],31)

    def test_crossrefs_keep_distinct_vowels_and_old_book_reference(self):
        a=get('entries_bayna_print156_left_top_20261214.json','bayna_print156_20261214_007')
        self.assertEqual(a['arabic'],n('رُضَّعٌ'))
        self.assertEqual(a['source_provenance']['cross_reference'],'رَضِيعٌ')
        self.assertIn('رُضُعٍ',a['usage_note_ar'])
        b=get('entries_bayna_textbook_v4u02_20261211.json','bayna_textbook_v4u02_035')
        self.assertEqual(b['source_provenance']['cross_reference'],'رَضِيَ')
        self.assertEqual(b['book_references'][0]['printed_glossary_position'],35)
