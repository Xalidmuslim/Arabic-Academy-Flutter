import json
import unicodedata
import unittest
from pathlib import Path

DATA=Path(__file__).resolve().parents[1]/'assets'/'data'
PRINT_R='entries_bayna_print238_right_20261215.json'
PRINT_L='entries_bayna_print238_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC',s)


def read(name):
    return json.loads((DATA/name).read_text())


def card(name,id):
    return next(e for e in read(name)['entries'] if e['id']==id)


class Print238(unittest.TestCase):
    def test_exact_print_sequences(self):
        manifest=json.dumps(read('corpus_manifest.json'),ensure_ascii=False)
        for file,col,heads in [
            (PRINT_R,'right',['عُمَلَاءُ','عِمْلَاقٌ','عَمِهَ','عَمِيَ','عَمْيَاءُ']),
            (PRINT_L,'left',['عَمِيقٌ','عَنَّ','عَنَا','عَنَاءٌ','عَنَاكِبُ','عَنَاوِينُ'])
        ]:
            self.assertIn(file,manifest)
            batch=read(file)
            self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_column']),(238,243,col))
            self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,heads)))
        self.assertEqual(read(PRINT_R)['entries'][2]['examples_ar'][1],n('وَنَذَرُهُمْ فِي طُغْيَانِهِمْ يَعْمَهُونَ'))
        self.assertEqual(read(PRINT_R)['entries'][3]['examples_ar'][1],n('فَإِنَّهَا لَا تَعْمَى الْأَبْصَارُ وَلَكِنْ تَعْمَى الْقُلُوبُ الَّتِي فِي الصُّدُورِ'))
        self.assertEqual(read(PRINT_L)['entries'][2]['example_evidence'][1],'printed_quran_full_verse')

    def test_stable_ids_and_continuation(self):
        dean=card('entries_bayna_textbook_v2u05_20261210.json','bayna_textbook_v2u05_041')
        self.assertEqual(dean['source_provenance']['continued_print_column'],'left')
        self.assertTrue(dean['examples_ar'][1].endswith(n('رُتْبَةِ عَمِيدٍ.')))
        grape=card('entries.json','l1u5_015')
        self.assertEqual(grape['example_evidence'][2],'printed_quran_full_verse')
        self.assertEqual(grape['examples_ar'][2],n('أَوْ تَكُونَ لَكَ جَنَّةٌ مِنْ نَخِيلٍ وَعِنَبٍ فَتُفَجِّرَ الْأَنْهَارَ خِلَالَهَا تَفْجِيرًا'))
        self.assertEqual(card('entries_nouns_commerce_20261025.json','ind_noun_commerce_20261026_009')['arabic'],n('عَمِيلٌ'))
