import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT_R = 'entries_bayna_print235_right_20261215.json'
PRINT_L = 'entries_bayna_print235_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print235(unittest.TestCase):
    def test_exact_print_sequences(self):
        manifest = json.dumps(read('corpus_manifest.json'), ensure_ascii=False)
        for file,col,heads in [
            (PRINT_R,'right',['عُقَابٌ','عَقَبَ','عَقِبٌ','عَقَبَةٌ','عَقَّدَ','عِقْدٌ','عُقْدَةٌ','عَقَلَ']),
            (PRINT_L,'left',['عَقْلِيَّةٌ','عُقُودٌ','عَقِيقٌ','عَقِيقَةٌ','عَقِيمٌ','عُكَّازٌ','عَكَّرَ'])
        ]:
            self.assertIn(file,manifest)
            batch = read(file)
            self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_column']),(235,240,col))
            self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,heads)))
        self.assertEqual(read(PRINT_R)['entries'][-1]['source_provenance']['continued_print_column'],'left')

    def test_homographs_and_exact_boundaries(self):
        bird,heel,*_=read(PRINT_R)['entries'][0:3:2]
        punishment=card('entries_bayna_textbook_v2u14_20261210.json','bayna_textbook_v2u14_039')
        self.assertEqual((bird['arabic'],punishment['arabic']),(n('عُقَابٌ'),n('عِقَابٌ')))
        self.assertEqual(heel['examples_ar'][1],n('أَتِمُّوا الْوُضُوءَ وَيْلٌ لِلْأَعْقَابِ مِنَ النَّارِ'))
        self.assertEqual(heel['example_evidence'][1],'printed_hadith_text_without_isnad')
        necklace=read(PRINT_R)['entries'][5]
        contract=card('entries.json','l2u03_010')
        self.assertEqual((necklace['arabic'],contract['arabic']),(n('عِقْدٌ'),n('عَقْدٌ')))
        knot=read(PRINT_R)['entries'][6]
        self.assertEqual(knot['examples_ar'],list(map(n,['وَاحْلُلْ عُقْدَةً مِنْ لِسَانِي','وَمِنْ شَرِّ النَّفَّاثَاتِ فِي الْعُقَدِ'])))
        sterile=read(PRINT_L)['entries'][4]
        self.assertEqual(sterile['example_evidence'][1],'printed_quran_excerpt')
        self.assertTrue(sterile['examples_ar'][1].endswith(n('وَيَجْعَلُ مَنْ يَشَاءُ عَقِيمًا')))
