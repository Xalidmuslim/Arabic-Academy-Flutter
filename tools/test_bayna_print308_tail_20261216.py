import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print308Tail(unittest.TestCase):
    def test_right_tail_new_entries_and_preserved_ocean_cards(self):
        fname = 'entries_bayna_print308_right_tail_20261216.json'
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        d = read(fname)
        self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                         (308, 311, SCAN))
        self.assertEqual([x['arabic'] for x in d['entries']], list(map(n, 'مَحْمُومٌ مِحْنَةٌ'.split())))
        for source, key in [
            ('entries_level2_13_14.json', 'l2u13_006'),
            ('entries_level3_13_14.json', 'l3u14_008'),
            ('entries_nouns_environment_20261025.json', 'ind_noun_environment_20261026_039'),
        ]:
            ocean = card(source, key)
            self.assertEqual(ocean['source_provenance']['print_segment'], 'right_tail')
            self.assertIn(n('يَتَأَثَّرُ الْإِنْسَانُ بِالْمُحِيطِ الَّذِي يَعِيشُ فِيهِ.'), ocean['examples_ar'])
            self.assertTrue(any(n('الْوَسَطُ') in gloss for gloss in ocean['additional_meanings_ar']))
