import json
import unittest
import unicodedata
from pathlib import Path


class Print182RightBottomTest(unittest.TestCase):
    def test_homographs_remain_separate_and_fish_keeps_id(self):
        D = Path('assets/data')
        norm = lambda s: unicodedata.normalize('NFC', s)
        def row(file, id):
            return next(x for x in json.loads((D/file).read_text())['entries'] if x['id'] == id)
        h = row('entries_bayna_textbook_v2u15_20261210.json','bayna_textbook_v2u15_032')
        self.assertEqual(h['source_provenance']['quran_reference'],'17:36')
        self.assertEqual(h['examples_ar'][0],norm('إِنَّ السَّمْعَ وَالْبَصَرَ وَالْفُؤَادَ كُلُّ أُولَئِكَ كَانَ عَنْهُ مَسْؤُولًا'))
        v = row('entries.json','level1_topic1_037')
        self.assertEqual(v['source_provenance']['pdf_page'],186)
        self.assertIn(norm('اِسْمَعْ كَلَامَ وَالِدَيْكَ وَلَا تُخَالِفْهُمَا.'),v['examples_ar'])
        self.assertEqual(v['book_references'][0]['index'],37)
        f = row('entries.json','l1u5_010')
        self.assertEqual(f['source_provenance']['cross_reference'],norm('سَمَكَةٌ'))
        self.assertEqual(f['book_references'][0]['printed_glossary_position'],20)
        self.assertFalse(any(x=='printed_source_example' for x in f['example_evidence']))
