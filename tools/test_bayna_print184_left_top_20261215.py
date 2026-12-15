import json
import unittest
import unicodedata
from pathlib import Path


class Print184ColumnCrossingTest(unittest.TestCase):
    def test_wall_distinct_from_plural_and_surah_sources(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print184_left_top_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        wall, surahs = json.loads((d/f).read_text())['entries']
        self.assertEqual(wall['arabic'], n('سُورٌ'))
        self.assertEqual(wall['source_provenance']['print_column'], 'right')
        self.assertEqual(wall['source_provenance']['example_continuation_column'], 'left')
        self.assertEqual(wall['examples_ar'][0], n('فَضُرِبَ بَيْنَهُمْ بِسُورٍ لَهُ بَابٌ بَاطِنُهُ فِيهِ الرَّحْمَةُ'))
        self.assertEqual(surahs['arabic'], n('سُوَرٌ'))
        self.assertEqual(surahs['source_provenance']['cross_reference'], n('سُورَةٌ'))
        chapter = next(x for x in json.loads((d/'entries_level3_01_02.json').read_text())['entries'] if x['id']=='l3u01_008')
        self.assertEqual(chapter['source_provenance']['quran_reference'], '10:38')
        self.assertEqual(chapter['example_evidence'][1], 'printed_quran_excerpt')
        self.assertTrue(chapter['examples_ar'][1].endswith(n('إِنْ كُنْتُمْ صَادِقِينَ')))
        self.assertEqual(chapter['book_references'][0]['printed_glossary_page'], 173)
