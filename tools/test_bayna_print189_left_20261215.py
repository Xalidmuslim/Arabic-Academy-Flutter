import json
import unicodedata
import unittest
from pathlib import Path


class Print189LeftTest(unittest.TestCase):
    def test_vowels_pronouns_and_quote_boundaries(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print189_left_top_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        personal, severity = json.loads((data / f).read_text())['entries']
        self.assertEqual(personal['arabic'], n('شَخْصِيٌّ'))
        self.assertEqual(severity['arabic'], n('شِدَّةٌ'))
        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)
        mark = row('entries_level2_07_08.json', 'l2u07_025')
        self.assertEqual(mark['arabic'], n('شَدَّةٌ'))
        trait = row('entries_level2_11_12.json', 'l2u12_007')
        self.assertTrue(trait['examples_ar'][0].endswith(n('يَهَابُهُ الْجَمِيعُ.')))
        pull = row('entries_bayna_textbook_v3u04_20261210.json', 'bayna_textbook_v3u04_026')
        self.assertEqual(pull['examples_ar'][2], n('قَالَ سَنَشُدُّ عَضُدَكَ بِأَخِيكَ'))
        b = 'entries_bayna_print189_left_bottom_20261215.json'
        deviate, plural, buy, laws = json.loads((data / b).read_text())['entries']
        self.assertEqual(deviate['example_evidence'][1], 'printed_report_variant_with_attribution_caveat')
        self.assertEqual(deviate['examples_ar'][1], n('وَمَنْ شَذَّ شَذَّ فِي النَّارِ.'))
        self.assertEqual(plural['source_provenance']['cross_reference'], n('شَاذٌّ'))
        self.assertEqual(buy['arabic'], n('شِرَاءٌ'))
        self.assertEqual(laws['arabic'], n('شَرَائِعُ'))
        bad = row('entries_bayna_textbook_v3u04_20261210.json', 'bayna_textbook_v3u04_027')
        self.assertEqual(bad['source_provenance']['quran_references'], ['3:180', '99:8'])
        self.assertTrue(bad['examples_ar'][0].endswith(n('بَلْ هُوَ شَرٌّ لَهُمْ')))
        drink = row('entries_bayna_textbook_v1u5_20261209.json', 'bayna_textbook_v1u5_023')
        self.assertEqual(drink['examples_ar'][1], n('يَخْرُجُ مِنْ بُطُونِهَا شَرَابٌ مُخْتَلِفٌ أَلْوَانُهُ'))
