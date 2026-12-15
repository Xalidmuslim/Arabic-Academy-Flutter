"""Printed p. 227, right upper: preserve three distinct Qur'an witnesses."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
def row(f,k):
    return next(r for r in data(f)['entries'] if r['id']==k)
class Print227TopTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print227_right_top_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(227,232,'right'))
        e,=obj['entries']
        self.assertEqual(e['arabic'],n('عَبَّرَ'))
        self.assertIn(n('يُعَبِّرُ'),e['grammar'][0])
        self.assertIn(n('عَبَرَ يَعْبُرُ'),e['usage_note_ar'])
        self.assertEqual(e['source_provenance']['quran_reference'],'12:43')
        self.assertEqual(e['examples_ar'][2],n('يَا أَيُّهَا الْمَلَأُ أَفْتُونِي فِي رُؤْيَايَ إِنْ كُنْتُمْ لِلرُّؤْيَا تَعْبُرُونَ'))
        a=row('entries_level2_11_12.json','l2u11_035')
        b=row('entries_bayna_textbook_v2u11_20261210.json','bayna_textbook_v2u11_044')
        self.assertEqual(a['source_provenance']['quran_reference'],'13:36')
        self.assertEqual(a['examples_ar'][1],n('قُلْ إِنَّمَا أُمِرْتُ أَنْ أَعْبُدَ اللَّهَ وَلَا أُشْرِكَ بِهِ إِلَيْهِ أَدْعُو وَإِلَيْهِ مَآبِ'))
        self.assertEqual(b['source_provenance']['quran_reference'],'25:63')
        self.assertEqual(b['examples_ar'][0],n('وَعِبَادُ الرَّحْمَنِ الَّذِينَ يَمْشُونَ عَلَى الْأَرْضِ هَوْنًا وَإِذَا خَاطَبَهُمُ الْجَاهِلُونَ قَالُوا سَلَامًا'))
