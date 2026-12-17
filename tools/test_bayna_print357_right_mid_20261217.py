import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print357RightMiddle(unittest.TestCase):
    def test_support_verb_and_victory_noun_keep_their_own_witnesses(self):
        a,b,c,d=rows('entries_bayna_print357_right_mid_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c,d)],list(map(n,['نَصَرَ','نَصْرٌ','نَصْرَانِيٌّ','نَصَعَ'])))
        self.assertEqual(a['example_evidence'][1:3],['printed_hadith_excerpt_sahih_bukhari_2444','printed_quran_excerpt'])
        self.assertEqual(a['examples_ar'][2],n('إِنْ تَنْصُرُوا اللَّهَ يَنْصُرْكُمْ'))
        self.assertIn(n('بِمَنْعِهِ مِنَ الظُّلْمِ'),a['usage_note_ar'])
        self.assertEqual(b['example_evidence'][1],'printed_quran_full_verse')
        self.assertIn(n('هَزِيمَةٌ'),b['antonyms'][0])
    def test_plural_witness_and_clear_color_evidence(self):
        _,_,c,d=rows('entries_bayna_print357_right_mid_20261217.json')
        self.assertEqual(c['examples_ar'][1],n('وَمِنَ الَّذِينَ قَالُوا إِنَّا نَصَارَى'))
        self.assertEqual(c['example_evidence'][1],'printed_quran_excerpt_plural_form')
        self.assertIn(n('خَفِيَ'),d['antonyms'][0])
        self.assertIn(n('لَوْنُ السَّيَّارَةِ'),d['examples_ar'][1])
