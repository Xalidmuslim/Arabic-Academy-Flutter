import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print349LeftTail(unittest.TestCase):
    def test_exact_printed_headwords_and_quran_boundaries(self):
        r=rows('entries_bayna_print349_left_tail_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n(x) for x in ('نَاصِعٌ','نَاصِيَةٌ','نَاضَلَ','نَاطِقٌ','نَاظِرٌ')])
        self.assertEqual(r[1]['examples_ar'][0],n('فَيُؤْخَذُ بِالنَّوَاصِي وَالْأَقْدَامِ'))
        self.assertEqual(r[1]['example_evidence'][0],'printed_quran_excerpt')
        self.assertEqual(r[4]['examples_ar'][1],n('وُجُوهٌ يَوْمَئِذٍ نَاضِرَةٌ ۝ إِلَى رَبِّهَا نَاظِرَةٌ'))
        self.assertEqual(r[4]['example_evidence'][1],'printed_quran_two_full_verses')
    def test_waterwheel_existing_textbook_card_retains_source_and_examples(self):
        a=next(x for x in rows('entries_bayna_textbook_v4u16_20261212.json') if x['id']=='bayna_textbook_v4u16_050')
        self.assertEqual(a['source_provenance']['print_segment'],'tail')
        self.assertEqual(a['source_provenance']['printed_page'],349)
        self.assertIn(n('دَارَتِ النَّاعُورَةُ قُرْبَ الْحَقْلِ.'),a['examples_ar'])
        self.assertIn(n('نَوَاعِيرُ'),a['grammar'][0])
