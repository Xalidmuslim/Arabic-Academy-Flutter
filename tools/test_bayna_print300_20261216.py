import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read

R = 'entries_bayna_print300_right_20261216.json'
L = 'entries_bayna_print300_left_20261216.json'


class Print300(unittest.TestCase):
    def test_inventory_and_unconfirmed_plural(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'مَاعَ مَاعِزٌ مَاعُونٌ مَانِعٌ'),
                                 (L, 'left', 'مَبَاحِثُ مُبَاحَثَةٌ مُبَالَاةٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            group = read(f)
            self.assertEqual((group['printed_page'], group['pdf_page'], group['print_column']), (300, 303, column))
            self.assertEqual(group['original_scan_sha256'], SCAN)
            self.assertEqual([x['arabic'] for x in group['entries']], list(map(n, words.split())))
        goat = card(R, 'bayna_print300_right_20261216_1126')
        self.assertEqual(goat['source_provenance']['unconfirmed_printed_form'], 'أمعز')
        self.assertNotIn(n('أَمْعُزٌ'), goat['grammar'][0])
        barrier = card(R, 'bayna_print300_right_20261216_1128')
        self.assertEqual(barrier['source_provenance']['print_continuation_column'], 'left')
        self.assertEqual(len(barrier['examples_ar']), 2)

    def test_homographs_and_excerpt_boundary(self):
        wealth = card('entries_bayna_textbook_v4u01_20261210.json', 'bayna_textbook_v4u01_055')
        lean = card('entries_bayna_textbook_v2u03_20261210.json', 'bayna_textbook_v2u03_057')
        self.assertEqual((wealth['arabic'], lean['arabic']), (n('مَالٌ'), n('مَالَ')))
        self.assertEqual(wealth['source_provenance']['quran_reference'], '64:15')
        keeper = card('entries_bayna_textbook_v3u10_20261210.json', 'bayna_textbook_v3u10_044')
        self.assertTrue(keeper['examples_ar'][1].endswith(n('قَالَ إِنَّكُمْ')))
        self.assertEqual(keeper['example_evidence'][1], 'printed_quran_excerpt')
