import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print346LeftTail(unittest.TestCase):
    def test_printed_plural_cross_references(self):
        r=rows('entries_bayna_print346_left_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('مَيَازِيبُ'),n('مَيَامِينُ'),n('مِيَاهٌ')])
        self.assertEqual([x['source_provenance']['cross_reference'] for x in r],[n('مِيزَابٌ'),n('مَيْمُونٌ'),n('مَاءٌ')])
        self.assertTrue(all(x['visual_verification']['print_segment']=='tail' for x in r))
    def test_stable_ids_and_full_separate_verse(self):
        m,= [x for x in rows('entries_bayna_textbook_v3u03_20261210.json') if x['id']=='bayna_textbook_v3u03_041']
        self.assertEqual(m['source_provenance']['quran_reference'],'39:30')
        self.assertEqual(m['examples_ar'][1],n('إِنَّكَ مَيِّتٌ وَإِنَّهُمْ مَيِّتُونَ'))
        self.assertEqual(m['example_evidence'][1],'printed_quran_full_verse')
        m,= [x for x in rows('entries_bayna_textbook_v3u12_20261210.json') if x['id']=='bayna_textbook_v3u12_056']
        self.assertEqual(m['examples_ar'][0],n('هُوَ مَيَّالٌ إِلَى الْحَقِّ.'))
