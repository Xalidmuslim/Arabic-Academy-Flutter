import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read

R = 'entries_bayna_print302_right_20261216.json'
L = 'entries_bayna_print302_left_20261216.json'


class Print302(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'مُتَأَكِّدٌ مَتَاعٌ مُتَّجِهٌ مُتَحَضِّرٌ'),
                                 (L, 'left', 'مُتَخَطٍّ مُتَخَلِّفٌ مُتَرَاكِمٌ مُتَسَائِلٌ مُتَسَاقِطٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            group = read(f)
            self.assertEqual((group['printed_page'], group['pdf_page'], group['print_column']), (302, 305, column))
            self.assertEqual(group['original_scan_sha256'], SCAN)
            self.assertEqual([x['arabic'] for x in group['entries']], list(map(n, words.split())))

    def test_citations_and_existing_ids(self):
        wrapper = card('entries_bayna_textbook_v3u14_20261207.json','bayna_textbook_v3u14_063')
        self.assertEqual(wrapper['source_provenance']['quran_references'], ['74:1', '74:2'])
        self.assertEqual(wrapper['examples_ar'][1], n('يَا أَيُّهَا الْمُدَّثِّرُ'))
        self.assertEqual(wrapper['examples_ar'][2], n('قُمْ فَأَنْذِرْ'))
        plural = card('entries_bayna_textbook_v1u16_20261209.json','bayna_textbook_v1u16_040')
        self.assertEqual(plural['source_provenance']['cross_reference'], n('مَتْحَفٌ'))
        self.assertTrue(plural['book_references'])
