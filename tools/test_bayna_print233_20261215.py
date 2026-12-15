import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'assets' / 'data'
PRINT_R = 'entries_bayna_print233_right_20261215.json'
PRINT_L = 'entries_bayna_print233_left_20261215.json'


def n(s):
    return unicodedata.normalize('NFC', s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, id):
    return next(e for e in read(name)['entries'] if e['id'] == id)


class Print233(unittest.TestCase):
    def test_exact_print_sequences(self):
        manifest = json.dumps(read('corpus_manifest.json'), ensure_ascii=False)
        for file, col, heads in [
            (PRINT_R,'right',['عَشِقَ','عَشِيرَةٌ','عَصَافِيرُ','عُصْبَةٌ','عَصَبِيَّةٌ']),
            (PRINT_L,'left',['عَصَمَ','عُصُورٌ','عَضَّ','عُضَالٌ','عَضُدٌ']),
        ]:
            self.assertIn(file,manifest)
            batch = read(file)
            self.assertEqual((batch['printed_page'],batch['pdf_page'],batch['print_column']),(233,238,col))
            self.assertEqual([x['arabic'] for x in batch['entries']],list(map(n,heads)))
            for e in batch['entries']:
                for key in ('source_provenance','visual_verification'):
                    info = e[key]
                    self.assertEqual((info['printed_page'],info['print_segment']),(233,col))

    def test_preserved_homographs(self):
        staff = card('entries_bayna_textbook_v3u01_20261210.json','bayna_textbook_v3u01_021')
        disobey = card('entries_bayna_textbook_v3u04_20261210.json','bayna_textbook_v3u04_032')
        self.assertEqual((staff['arabic'],disobey['arabic']),(n('عَصًا'),n('عَصَى')))
        self.assertEqual(staff['source_provenance']['printed_headword'],n('عَصَا'))
        self.assertEqual(staff['example_evidence'][0],'printed_quran_full_verse')
        self.assertEqual(disobey['examples_ar'][1],n('وَعَصَى آدَمُ رَبَّهُ فَغَوَى'))
        historic = card('entries_level4_draft_07_08.json','l4draft08_010')
        press = card('entries_editorial_culinary_20261026.json','editorial_culinary_20261026_022')
        self.assertEqual(historic['source_provenance']['continued_print_column'],'left')
        self.assertEqual(historic['example_evidence'][1],'printed_quran_two_full_verses')
        self.assertNotEqual(historic.get('source_provenance'),press.get('source_provenance'))

    def test_protection_quote_boundaries(self):
        protect = next(e for e in read(PRINT_L)['entries'] if e['arabic']==n('عَصَمَ'))
        self.assertEqual(protect['examples_ar'][1],n('قَالَ سَآوِي إِلَى جَبَلٍ يَعْصِمُنِي مِنَ الْمَاءِ قَالَ لَا عَاصِمَ الْيَوْمَ مِنْ أَمْرِ اللَّهِ إِلَّا مَنْ رَحِمَ'))
        self.assertEqual(protect['example_evidence'][1],'printed_quran_excerpt')
