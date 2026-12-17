import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
def n(x): return normalize('NFC',x)
def rows(): return json.loads((D/'entries_bayna_print370_left_tail_20261217.json').read_text())['entries']

class Print370LeftTail(unittest.TestCase):
    def test_pronoun_and_quran_citations(self):
        pro,_,_,verb,_=rows()
        self.assertEqual(pro['arabic'],'هُمْ')
        self.assertEqual(pro['source_provenance']['quran_reference'],'3:167')
        self.assertEqual(pro['examples_ar'][1],n('هُمْ لِلْكُفْرِ يَوْمَئِذٍ أَقْرَبُ مِنْهُمْ لِلْإِيمَانِ'))
        self.assertEqual(pro['example_evidence'][1],'printed_quran_excerpt')
        self.assertIn('يَهْمِزُ',verb['grammar'][0])
        self.assertEqual(verb['source_provenance']['quran_reference'],'23:97')
        self.assertEqual(verb['example_evidence'][1],'printed_quran_full_verse')

    def test_himma_and_fire_vowels(self):
        _,will,fire,_,_=rows()
        self.assertEqual(will['arabic'],n('هِمَّةٌ'))
        self.assertIn('هِمَمٌ',will['grammar'][0])
        self.assertIn('يَهْمُدُ',fire['grammar'][0])
        self.assertEqual(fire['examples_ar'][0],n('انْتَهَى الْحَطَبُ فَهَمَدَتِ النَّارُ.'))

    def test_hamza_continuation_does_not_import_next_humaza_entry(self):
        *_,letter=rows()
        self.assertEqual(letter['arabic'],'هَمْزَةٌ')
        self.assertEqual((letter['source_provenance']['printed_page'],letter['source_provenance']['continuation_printed_page'],letter['source_provenance']['continuation_pdf_page']), (370,371,374))
        self.assertEqual(letter['examples_ar'][1:], ['وَانْتَظِرْ','أَنَا'])
        self.assertEqual(letter['additional_meanings_ar'],[])
