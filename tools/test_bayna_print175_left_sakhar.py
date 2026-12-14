import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint175LeftSakharTest(unittest.TestCase):
    def test_sakhar_and_sakkhar_keep_separate_id_and_evidence(self):
        def row(path, id):
            return next(x for x in json.loads((D / path).read_text())['entries'] if x['id'] == id)
        force = row('entries_bayna_textbook_v3u10_20261210.json', 'bayna_textbook_v3u10_031')
        mock = row('entries_level3_07_08.json', 'l3u08_031')
        self.assertEqual(force['book_references'][0]['printed_glossary_position'], 31)
        self.assertFalse(mock['book_references'][0]['official_end_glossary_checked'])
        self.assertEqual(force['source_provenance']['quran_references'], ['43:13', '69:7'])
        self.assertEqual(mock['source_provenance']['quran_references'], ['11:38', '9:79'])
        self.assertEqual(force['examples_ar'][4], normalize('NFC', 'سَخَّرَهَا عَلَيْهِمْ سَبْعَ لَيَالٍ'))
        self.assertEqual(mock['examples_ar'][2], normalize('NFC', 'فَيَسْخَرُونَ مِنْهُمْ سَخِرَ اللَّهُ مِنْهُمْ وَلَهُمْ عَذَابٌ أَلِيمٌ'))
        self.assertTrue(all(x['visual_verification']['printed_page'] == 175 for x in [force, mock]))
