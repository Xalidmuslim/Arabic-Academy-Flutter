import json
import unittest
from pathlib import Path
from unicodedata import normalize

class BaynaPrint176LeftBottomTests(unittest.TestCase):
    def test_variant_links_and_cross_page_source(self):
        path = 'assets/data/entries_bayna_print176_left_bottom_20261214.json'
        self.assertIn(path, Path('assets/data/corpus_manifest.json').read_text())
        nobles, lamp, road, garment = json.loads(Path(path).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (nobles, lamp, road, garment)], ['سُرَاةٌ', 'سِرَاجٌ', 'سِرَاطٌ', 'سِرْبَالٌ'])
        self.assertEqual(nobles['source_provenance']['printed_headword'], 'سُرَاةٌ')
        self.assertEqual(lamp['examples_ar'][1], normalize('NFC', 'وَجَعَلْنَا سِرَاجًا وَهَّاجًا'))
        self.assertEqual(road['source_provenance']['cross_reference'], 'صِرَاطٌ')
        self.assertEqual(garment['source_provenance']['continuation_pdf_page'], 181)
        self.assertEqual(garment['examples_ar'][1], normalize('NFC','وَجَعَلَ لَكُمْ سَرَابِيلَ تَقِيكُمُ الْحَرَّ وَسَرَابِيلَ تَقِيكُمْ بَأْسَكُمْ'))
        i = json.loads(Path('assets/data/entries_bayna_textbook_v3u09_20261210.json').read_text())['entries']
        trousers = next(x for x in i if x['id'] == 'bayna_textbook_v3u09_029')
        self.assertEqual(trousers['source_provenance']['cross_reference'], 'سِرْوَالٌ')
        self.assertEqual([(r['book'], r['chapter'], r['printed_glossary_position']) for r in trousers['book_references']], [(3,9,29)])
        self.assertTrue(all(not x['book_references'] for x in (nobles, lamp, road, garment)))
