import json
import unicodedata
import unittest
from pathlib import Path


class Print191FinishTest(unittest.TestCase):
    def test_examples_are_labelled_and_homographs_remain_distinct(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print191_left_bottom_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        shine, passes, ray, ravine = json.loads((data / f).read_text())['entries']
        self.assertEqual(passes['source_provenance']['cross_reference'], n('شِعْبٌ'))
        self.assertEqual(ravine['arabic'], n('شِعْبٌ'))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)

        people = row('entries_level2_09_10.json', 'l2u09_007')
        self.assertEqual(people['arabic'], n('شَعْبٌ'))
        self.assertEqual(people['source_provenance']['example_continuation_pdf_page'], 196)
        self.assertEqual(people['examples_ar'][1], n('وَجَعَلْنَاكُمْ شُعُوبًا وَقَبَائِلَ لِتَعَارَفُوا'))
        law = row('entries_bayna_textbook_v4u05_20261211.json', 'bayna_textbook_v4u05_025')
        self.assertEqual(law['examples_ar'][1], n('ثُمَّ جَعَلْنَاكَ عَلَى شَرِيعَةٍ مِنَ الْأَمْرِ فَاتَّبِعْهَا'))
        noble = row('entries.json', 'l1u12_014')
        self.assertEqual(noble['example_evidence'][1], 'printed_hadith_paraphrase_not_verbatim')
        self.assertIn(n('إِذَا سَرَقَ فِيهِمُ الضَّعِيفُ'), noble['examples_ar'][1])
        half = row('entries_bayna_textbook_v4u04_20261211.json', 'bayna_textbook_v4u04_025')
        self.assertEqual(half['source_provenance']['quran_reference'], '2:144')
        self.assertTrue(half['examples_ar'][1].endswith(n('فَوَلُّوا وُجُوهَكُمْ شَطْرَهُ')))
