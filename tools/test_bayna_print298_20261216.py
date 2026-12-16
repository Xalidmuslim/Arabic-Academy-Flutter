import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read

R = 'entries_bayna_print298_right_20261216.json'
L = 'entries_bayna_print298_left_20261216.json'


class Print298(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'مَؤُونَةٌ'),
                                 (L, 'left', 'مَائِجٌ مَائِعٌ مَاثَلَ مَاثِلٌ مَاجَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            group = read(f)
            self.assertEqual((group['printed_page'], group['pdf_page'], group['print_column']), (298, 301, column))
            self.assertEqual(group['original_scan_sha256'], SCAN)
            self.assertEqual([x['arabic'] for x in group['entries']], list(map(n, words.split())))
        stores = card(R, 'bayna_print298_right_20261216_1107')
        self.assertIn(n('الْمُؤَنَ الْحَرْبِيَّةَ'), stores['examples_ar'][1])
        self.assertEqual(stores['example_evidence'][:2], ['printed_source_example'] * 2)

    def test_distinct_printed_uses_and_existing_ids(self):
        particle = card('entries.json', 'l1u4_030')
        self.assertEqual(particle['source_provenance']['printed_headword'], n('مَا (النَّافِيَةُ)'))
        self.assertEqual(particle['source_provenance']['parallel_printed_headword'], n('مَا (تَعَجُّبِيَّةٌ)'))
        self.assertEqual(particle['source_provenance']['quran_references'], ['18:5', '2:175'])
        self.assertTrue(particle['book_references'])
        for f, i in [('entries.json', 'l1u5_013'), ('entries_level3_13_14.json', 'l3u14_001')]:
            water = card(f, i)
            self.assertEqual(water['arabic'], n('مَاءٌ'))
            self.assertEqual(water['source_provenance']['quran_reference'], '21:30')
            self.assertTrue(water['book_references'])
