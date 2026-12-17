import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print346LeftMiddle(unittest.TestCase):
    def test_existing_cards_keep_textbook_identity(self):
        for f,i,k in [('entries_bayna_textbook_v2u08_20261210.json','bayna_textbook_v2u08_048',82),('entries_level2_07_08.json','l2u08_015',15)]:
            x=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(x['book_references'][0]['index'],k)
            self.assertEqual((x['source_provenance']['printed_page'],x['visual_verification']['pdf_page']),(346,349))
        x=next(x for x in rows('entries_bayna_textbook_v2u08_20261210.json') if x['id']=='bayna_textbook_v2u08_048')
        self.assertEqual(x['examples_ar'][1],n('كُلُّ مَوْلُودٍ يُولَدُ عَلَى الْفِطْرَةِ'))
        self.assertEqual(x['examples_ar'][2],n('وَلَا مَوْلُودٌ هُوَ جَازٍ عَنْ وَالِدِهِ شَيْئًا'))
    def test_mowla_quote_borders_and_tamwin(self):
        r=rows('entries_bayna_print346_left_mid_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('مَوْلًى'),n('مَوَّنَ')])
        self.assertEqual(r[0]['examples_ar'][0],n('اللَّهَ مَوْلَى الَّذِينَ آمَنُوا'))
        self.assertEqual(r[0]['example_evidence'][:2],['printed_quran_excerpt','printed_source_example'])
        self.assertIn(n('لِلْمُعْتِقِ وَالْمُعْتَقِ'),r[0]['usage_note_ar'])
        self.assertIn(n('تَمْوِينًا'),r[1]['grammar'][0])
