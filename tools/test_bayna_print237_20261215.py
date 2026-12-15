import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT_R = 'entries_bayna_print237_right_20261215.json'
PRINT_L = 'entries_bayna_print237_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print237(unittest.TestCase):
    def test_exact_print_sequences(self):
        manifest=json.dumps(read('corpus_manifest.json'),ensure_ascii=False)
        for file,col,heads in [
            (PRINT_R,'right',['عَلِمَ','عَلْمَانِيٌّ','عَلَنًا','عُلُوكٌ','عُلُومٌ']),
            (PRINT_L,'left',['عُمَّالٌ','عَمَالَةٌ','عَمَالِقَةٌ','عَمَدَ','عُمْرٌ','عَمَرَ','عَمَّرَ','عَمِشَ','عُمْقٌ'])
        ]:
            self.assertIn(file,manifest)
            batch=read(file)
            self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_column']),(237,242,col))
            self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,heads)))
        self.assertEqual(read(PRINT_R)['entries'][1]['source_provenance']['academic_variant_vowel'],n('عِلْمَانِيٌّ'))

    def test_distinct_homographs_and_exact_boundaries(self):
        self.assertEqual(card('entries_bayna_textbook_v4u09_20261211.json','bayna_textbook_v4u09_036')['arabic'],n('عِمَالَةٌ'))
        uncle=card('entries.json','l1u2_012')
        self.assertEqual(uncle['example_evidence'][3],'printed_quran_excerpt')
        self.assertTrue(uncle['examples_ar'][3].endswith(n('أَوْ بُيُوتِ عَمَّاتِكُمْ')))
        work=card('entries.json','l1u4_015')
        self.assertEqual(work['source_provenance']['continued_printed_page'],238)
        self.assertEqual(work['examples_ar'][3],n('لِمِثْلِ هَذَا فَلْيَعْمَلِ الْعَامِلُونَ'))
        age=read(PRINT_L)['entries'][4]
        self.assertEqual(age['source_provenance']['parallel_quran_references'],['16:70','22:5'])
        life=read(PRINT_L)['entries'][6]
        self.assertIn(n('يُعَمَّرُ'),life['examples_ar'][1])
        self.assertEqual(life['example_evidence'][1:3],['printed_quran_excerpt','printed_quran_excerpt'])
