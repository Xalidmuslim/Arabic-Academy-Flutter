import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
def n(s):
    return normalize('NFC',s)

class BaynaPrint156RightTopTest(unittest.TestCase):
    def test_bribe_vowel_variants_share_print_heading_and_stable_id(self):
        rows=json.loads((ROOT/'entries_level4_draft_11_12.json').read_text())['entries']
        e=next(e for e in rows if e['id']=='l4u12_012')
        self.assertEqual(e['arabic'],'رِشْوَةٌ')
        self.assertEqual(e['source_provenance']['printed_headword_variants'],['رِشْوَةٌ','رُشْوَةٌ'])
        self.assertEqual(e['source_provenance']['printed_plural'],'رُشًى')
        self.assertFalse(e['book_references'][0]['official_end_glossary_checked'])
        self.assertIn(n('لِتَكْسِبَ الْعَطَاءَ'),e['examples_ar'][0])
    def test_stacking_is_transitive_and_printed_example_preserved(self):
        e=json.loads((ROOT/'entries_bayna_print156_right_top_20261214.json').read_text())['entries'][0]
        self.assertEqual(e['arabic'],n('رَصَّ'))
        self.assertEqual(e['examples_ar'][0],n('رَصَّ الْعَامِلُ الْعُلَبَ فِي الصُّنْدُوقِ.'))
        self.assertIn(n('يَرُصُّ'),e['grammar'][0])
