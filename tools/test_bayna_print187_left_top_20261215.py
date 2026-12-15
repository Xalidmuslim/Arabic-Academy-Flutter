import json
import unittest
import unicodedata
from pathlib import Path


class Print187LeftTest(unittest.TestCase):
    def test_existing_distinctions_and_printed_citations(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print187_left_top_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        high, consult, windows, window, span, sated = json.loads((d/f).read_text())['entries']
        self.assertEqual(high['arabic'], n('شَاهِقٌ'))
        self.assertEqual(consult['examples_ar'][1], n('فَاعْفُ عَنْهُمْ وَاسْتَغْفِرْ لَهُمْ وَشَاوِرْهُمْ فِي الْأَمْرِ'))
        self.assertEqual(consult['source_provenance']['quran_reference'], '3:159')
        self.assertEqual(windows['source_provenance']['cross_reference'], n('شُبَّاكٌ'))
        self.assertEqual(window['arabic'], n('شُبَّاكٌ'))
        self.assertEqual(span['arabic'], n('شِبْرٌ'))
        self.assertEqual(sated['arabic'], n('شَبِعَ'))
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        watch = row('entries.json','l1u3_033')
        witness = row('entries_level2_13_14.json','l2u14_018')
        self.assertEqual(watch['arabic'], n('شَاهَدَ'))
        self.assertEqual(witness['arabic'], n('شَاهِدٌ'))
        self.assertEqual(witness['examples_ar'][0], n('وَشَهِدَ شَاهِدٌ مِنْ أَهْلِهَا'))
        self.assertEqual(row('entries_level2_11_12.json','l2u12_001')['source_provenance']['cross_reference'], n('شَابٌّ'))
        self.assertEqual(row('entries_daily_food_20261025.json','editorial_daily_food_20261025_063')['arabic'], n('شَبَعٌ'))
