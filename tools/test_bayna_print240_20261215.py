import json
import unicodedata
import unittest
from pathlib import Path

DATA=Path(__file__).resolve().parents[1]/'assets'/'data'
PRINT_R='entries_bayna_print240_right_20261215.json'
PRINT_L='entries_bayna_print240_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC',s)


def read(name):
    return json.loads((DATA/name).read_text())


def card(name,id):
    return next(e for e in read(name)['entries'] if e['id']==id)


class Print240(unittest.TestCase):
    def test_exact_print_sequences(self):
        manifest=json.dumps(read('corpus_manifest.json'),ensure_ascii=False)
        for file,col,heads in [
            (PRINT_R,'right',['عَهَرَ','عِهْنٌ','عُهُودٌ','عُوَاءٌ','عَوَائِدُ','عَوَائِلُ','عَوَاتِقُ','عَوَارِضُ','عَوَاصِفُ','عَوَاصِمُ','عَوَالِمُ','عَوَامُّ','عَوَانِسُ','عَوِجَ','عَوْدٌ']),
            (PRINT_L,'left',['عَوِرَ','عُورٌ','عَوْرَةٌ','عَوَزٌ','عَوَّضَ','عِوَضٌ','عَوَى','عَوِيصٌ','عَيِيَ','عِيَالٌ'])
        ]:
            self.assertIn(file,manifest)
            batch=read(file)
            self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_column']),(240,245,col))
            self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,heads)))
        self.assertEqual(read(PRINT_R)['entries'][-1]['source_provenance']['printed_headword'],n('عَوْدٌ وَعَوْدَةٌ'))
        self.assertEqual(read(PRINT_R)['entries'][1]['examples_ar'][0],n('وَتَكُونُ الْجِبَالُ كَالْعِهْنِ'))

    def test_distinct_homographs_and_quote_boundaries(self):
        stick=card('entries_bayna_textbook_v2u06_20261210.json','bayna_textbook_v2u06_044')
        self.assertEqual(stick['arabic'],n('عُودٌ'))
        self.assertEqual(read(PRINT_R)['entries'][-1]['arabic'],n('عَوْدٌ'))
        privacy=read(PRINT_L)['entries'][2]
        self.assertEqual(privacy['example_evidence'][1:3],['printed_quran_excerpt','printed_quran_excerpt'])
        self.assertEqual(privacy['examples_ar'][1],n('يَقُولُونَ إِنَّ بُيُوتَنَا عَوْرَةٌ'))
        self.assertTrue(privacy['examples_ar'][2].endswith(n('وَلَا عَلَيْهِمْ جُنَاحٌ بَعْدَهُنَّ')))
        self.assertEqual(read(PRINT_L)['entries'][6]['example_evidence'][0],'printed_poetry_excerpt')
