import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read

R = 'entries_bayna_print301_right_20261216.json'
L = 'entries_bayna_print301_left_20261216.json'


class Print301(unittest.TestCase):
    def test_inventory(self):
        manifest = read('corpus_manifest.json')['files']
        for f, column, words in ((R, 'right', 'مَبَالِغُ مَبَانٍ مُبْتَدِعٌ مُبْتَسِمٌ مَبْثُوثٌ مُبَرِّزٌ'),
                                 (L, 'left', 'مَبْنِيٌّ مَبِيتٌ مُبِيدَاتٌ')):
            self.assertIn(f'assets/data/{f}', manifest)
            group = read(f)
            self.assertEqual((group['printed_page'], group['pdf_page'], group['print_column']), (301, 304, column))
            self.assertEqual(group['original_scan_sha256'], SCAN)
            self.assertEqual([x['arabic'] for x in group['entries']], list(map(n, words.split())))
        for ident, target in [('_1132', 'مَبْلَغٌ'), ('_1133', 'مَبْنًى')]:
            x = card(R, 'bayna_print301_right_20261216' + ident)
            self.assertEqual(x['source_provenance']['cross_reference'], n(target))

    def test_sense_and_cross_column(self):
        ed = card('entries_bayna_textbook_v4u04_20261211.json','bayna_textbook_v4u04_039')
        self.assertEqual(ed['source_provenance']['print_continuation_column'], 'left')
        self.assertTrue(ed['examples_ar'][1].endswith(n('خَيْرٌ لِلْبَشَرِيَّةِ.')))
        fixed = card(L, 'bayna_print301_left_20261216_1138')
        building = card('entries_bayna_textbook_v2u13_20261210.json','bayna_textbook_v2u13_033')
        self.assertNotEqual(fixed['arabic'], building['arabic'])
        self.assertIn(n('مُعْرَبٌ'), fixed['antonyms'][0])
        self.assertIn('printed_source_example', building['example_evidence'])
