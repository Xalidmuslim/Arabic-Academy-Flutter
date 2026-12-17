import json
import unittest
import unicodedata as u
from pathlib import Path
F = Path('assets/data/entries_bayna_print329_right_tail_20261217.json')
class Print329RightTail(unittest.TestCase):
    def test_gullible_not_neglected(self):
        a,b=json.loads(F.read_text())['entries']
        self.assertEqual(a['arabic'],u.normalize('NFC','مُغَفَّلٌ'))
        self.assertEqual(a['example_evidence'],['printed_source_example'])
        self.assertIn('فَطِنٌ',a['antonyms'])
    def test_quote_boundaries_across_the_columns(self):
        a,b=json.loads(F.read_text())['entries']
        self.assertEqual(b['arabic'],'مَغْنَمٌ')
        self.assertEqual(b['source_provenance']['quran_reference'],'48:20')
        self.assertTrue(b['source_provenance']['print_example_continues_in_left_column'])
        self.assertEqual(b['example_evidence'][0],'printed_quran_excerpt_spanning_columns')
        self.assertTrue(b['examples_ar'][0].startswith(u.normalize('NFC','وَعَدَكُمُ اللَّهُ')))
        self.assertTrue(b['examples_ar'][0].endswith(u.normalize('NFC','أَيْدِيَ النَّاسِ عَنْكُمْ')))
