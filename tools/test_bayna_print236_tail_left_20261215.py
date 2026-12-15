import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT_R = 'entries_bayna_print236_right_tail_20261215.json'
PRINT_L = 'entries_bayna_print236_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print236TailLeft(unittest.TestCase):
    def test_exact_print_sequences(self):
        manifest = json.dumps(read('corpus_manifest.json'),ensure_ascii=False)
        for file,col,heads in [(PRINT_R,'right_tail',['عَلَانِيَةً']),(PRINT_L,'left',['عَلَفَ','عَلِقَ','عَلَكَ','عِلْكٌ'])]:
            self.assertIn(file,manifest)
            batch=read(file)
            self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_segment']),(236,241,col))
            self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,heads)))
        feed=read(PRINT_L)['entries'][0]
        self.assertEqual(feed['source_provenance']['print_present_vowel_status'],'uncertain_in_scan_academic_kasra_retained')

    def test_old_ids_and_text_boundaries(self):
        cause=card('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_068')
        self.assertEqual(cause['source_provenance']['continued_print_column'],'left')
        self.assertEqual(cause['examples_ar'][2],n('دَافَعَ الْمُتَّهَمُ عَنْ نَفْسِهِ بِعِلَلٍ ضَعِيفَةٍ.'))
        teacher=card('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_005')
        self.assertEqual(teacher['example_evidence'][2:4],['printed_quran_full_verse','printed_quran_two_full_verses'])
        self.assertEqual(teacher['examples_ar'][3],n('الَّذِي عَلَّمَ بِالْقَلَمِ عَلَّمَ الْإِنْسَانَ مَا لَمْ يَعْلَمْ'))
        plaque=card('entries.json','level1_topic1_030')
        self.assertEqual(plaque['arabic'],n('عَلَامَةٌ'))
        self.assertEqual(plaque['examples_ar'][2],n('حَصَلَ الطَّالِبُ عَلَى عَلَامَةٍ كَامِلَةٍ فِي الِاخْتِبَارِ.'))
