import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path('assets/data')
def get(file, ident):
    return next(e for e in json.loads((ROOT / file).read_text())['entries'] if e['id']==ident)
def n(x):
    return normalize('NFC',x)

class BaynaPrint156LeftMidTest(unittest.TestCase):
    def test_fragment_has_multiple_witnesses_but_no_assigned_single_verse(self):
        e=get('entries_bayna_textbook_v3u08_20261210.json','bayna_textbook_v3u08_027')
        p=e['source_provenance']
        self.assertEqual(p['quran_parallel_references'],['5:119','9:100','58:22','98:8'])
        self.assertNotIn('quran_reference',p)
        self.assertEqual(e['examples_ar'][0],n('رَضِيتُ بِالْإِسْلَامِ دِينًا.'))
        self.assertEqual(e['examples_ar'][1],n('رَضِيَ اللَّهُ عَنْهُمْ وَرَضُوا عَنْهُ'))
        self.assertTrue(e['book_references'])

    def test_plurals_recorded_separately_and_example_exact(self):
        a=get('entries_bayna_print156_left_mid_20261214.json','bayna_print156_20261214_008')
        self.assertEqual(a['arabic'],'رَضِيعٌ')
        self.assertEqual(a['source_provenance']['printed_plurals'],['رُضَعَاءُ',n('رُضَّعٌ')])
        self.assertEqual(a['source_provenance']['pdf_page'],160)
        self.assertEqual(a['examples_ar'][0],n('أَرْضَعَتِ الْمَرْأَةُ الرَّضِيعَ بَعْدَ مَوْتِ أُمِّهِ.'))
