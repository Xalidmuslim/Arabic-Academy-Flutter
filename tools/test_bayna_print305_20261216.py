import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read

FILE = 'entries_bayna_print305_right_20261216.json'


class Print305(unittest.TestCase):
    def test_right_inventory_and_homographs(self):
        self.assertIn(f'assets/data/{FILE}', read('corpus_manifest.json')['files'])
        d = read(FILE)
        self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                         (305, 308, SCAN))
        self.assertEqual([x['arabic'] for x in d['entries']],
                         list(map(n, 'مُثْمِرٌ مَثِيلٌ مَجَاعَةٌ مُجَامَلَةٌ'.split())))
        like = card('entries_bayna_textbook_v2u01_20261209.json', 'bayna_textbook_v2u01_058')
        self.assertEqual(like['examples_ar'][1], n('لَيْسَ كَمِثْلِهِ شَيْءٌ'))
        self.assertEqual(like['example_evidence'][1], 'printed_quran_excerpt')
        self.assertEqual(like['source_provenance']['quran_reference'], '42:11')
        proverb = card('entries_level3_11_12.json', 'l3u11_001')
        doubled = card('entries_bayna_textbook_v4u09_20261211.json', 'bayna_textbook_v4u09_046')
        self.assertEqual(len({n(x['arabic']) for x in [like, proverb, doubled]}), 3)
        free = card('entries_bayna_textbook_v4u05_20261211.json', 'bayna_textbook_v4u05_042')
        self.assertEqual(free['source_provenance']['printed_heading_forms'], list(map(n, 'مَجَّان مَجَّانًا'.split())))
        self.assertTrue(free['book_references'])
