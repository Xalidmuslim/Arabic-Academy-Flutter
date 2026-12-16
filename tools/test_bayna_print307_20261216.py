import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print307(unittest.TestCase):
    def test_right_top_inventory_and_meanings(self):
        fname = 'entries_bayna_print307_right_top_20261216.json'
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        d = read(fname)
        self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                         (307, 310, SCAN))
        self.assertEqual([x['arabic'] for x in d['entries']],
                         list(map(n, 'مُحْتَجٌّ مُحْتَسِبٌ مَحْتُومٌ'.split())))
        self.assertIn(n('عَلَى'), d['entries'][0]['usage_note_ar'])
        self.assertIn(n('بِدَلِيلٍ'), d['entries'][0]['usage_note_ar'])
        probable = card('entries_adjectives_cognition_20261025.json', 'ind_adjective_cognition_20261025_066')
        self.assertEqual(probable['arabic'], n('مُحْتَمَلٌ'))
        self.assertIn(n('مُحْتَمِلٌ'), probable['grammar'][0])
        self.assertEqual(probable['source_provenance']['print_segment'], 'right_top')

    def test_right_tail_inventory_and_cross_column(self):
        fname = 'entries_bayna_print307_right_tail_20261216.json'
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        d = read(fname)
        self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                         (307, 310, SCAN))
        self.assertEqual([x['arabic'] for x in d['entries']], list(map(n, 'مُحْرِجٌ مُحَرَّفٌ'.split())))
        self.assertIn(n('مُحَرِّفٌ'), d['entries'][1]['grammar'][0])
        engine = card('entries_level2_15_16.json', 'l2u16_015')
        self.assertEqual(engine['source_provenance']['continuation_column'], 'left')
        self.assertIn(n('تَعَطَّلَ مُحَرِّكُ الطَّائِرَةِ فِي الْمَطَارِ.'), engine['examples_ar'])
        self.assertIn(n('بَاعِثٌ'), engine['synonyms'])
