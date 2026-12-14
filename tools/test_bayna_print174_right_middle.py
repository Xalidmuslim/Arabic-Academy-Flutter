import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint174RightMiddleTest(unittest.TestCase):
    def test_existing_numbers_and_curtain_active_form(self):
        def get(f, i):
            return next(e for e in json.loads((D / f).read_text())['entries'] if e['id'] == i)
        sixteen = get('entries_bayna_textbook_v1u14_20261209.json', 'bayna_textbook_v1u14_027')
        self.assertIn(sixteen['book_reference'], sixteen['book_references'])
        self.assertEqual(sixteen['source_provenance']['editorial_expanded_feminine'], normalize('NFC', 'سِتَّ عَشْرَةَ'))
        six = get('entries_bayna_textbook_v1u2_20261208.json', 'bayna_textbook_v1u2_019')
        self.assertEqual(six['source_provenance']['quran_parallel_references'], ['7:54', '10:3'])
        curtain = get('entries.json', 'l1u3_014')
        self.assertEqual(curtain['source_provenance']['printed_plural'], 'سَتَائِرُ')
        self.assertEqual(curtain['examples_ar'][0], normalize('NFC', 'وَضَعْتُ السَّتَائِرَ عَلَى كُلِّ نَوَافِذِ الْبَيْتِ.'))
        newfile = 'entries_bayna_print174_right_middle_20261214.json'
        self.assertIn(newfile, (D / 'corpus_manifest.json').read_text())
        self.assertEqual(get(newfile, 'bayna_print174_20261214_005')['source_provenance']['cross_reference'], 'سِتَارَةٌ')
