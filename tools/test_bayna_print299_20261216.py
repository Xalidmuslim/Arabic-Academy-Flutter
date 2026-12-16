import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read

R = 'entries_bayna_print299_right_20261216.json'
L = 'entries_bayna_print299_left_20261216.json'


class Print299(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'مَاجِدٌ مَاجِنٌ مَادَ مَارٌّ مَارَ مَارِدٌ'),
                                 (L, 'left', 'مَارَى مَازَ مَازَحَ مَاسٌ مَاطِرٌ مَاطَلَ')):
            self.assertIn(f'assets/data/{f}', manifest)
            group = read(f)
            self.assertEqual((group['printed_page'], group['pdf_page'], group['print_column']), (299, 302, column))
            self.assertEqual(group['original_scan_sha256'], SCAN)
            self.assertEqual([x['arabic'] for x in group['entries']], list(map(n, words.split())))

    def test_distinct_readings_and_old_id(self):
        rebel = card(R, 'bayna_print299_right_20261216_1118')
        self.assertEqual(rebel['source_provenance']['print_continuation_column'], 'left')
        self.assertEqual(rebel['source_provenance']['quran_reference'], '37:7')
        self.assertIn(n('مُتَمَرِّدٌ عَاتٍ'), rebel['additional_meanings_ar'][0])
        self.assertIn(n('عِمْلَاقٌ'), rebel['meaning_ar'])
        distinguisher = card(L, 'bayna_print299_left_20261216_1120')
        self.assertEqual(distinguisher['source_provenance']['quran_reference'], '3:179')
        self.assertIn(n('حَتَّى يَمِيزَ'), distinguisher['examples_ar'][1])
        degree = card('entries_nouns_education_20261025.json', 'ind_noun_education_20261025_071')
        self.assertTrue(degree['book_references'])
        self.assertEqual(degree['source_provenance']['printed_page'], 299)
