import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print311Left(unittest.TestCase):
    def test_inventory_and_vowels(self):
        fname = 'entries_bayna_print311_left_20261216.json'
        obj = read(fname)
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column'], obj['original_scan_sha256']),
                         (311, 314, 'left', SCAN))
        self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, 'مَدًى مُدْيَةٌ مَدِيحٌ مَدِيدٌ'.split())))
        self.assertIn(n('مُدًى'), obj['entries'][1]['grammar'][0])
        self.assertIn(n('هِجَاءٌ'), obj['entries'][2]['antonyms'][1])
        self.assertIn(n('مُدُدٌ'), obj['entries'][3]['grammar'][0])

    def test_city_continuation_and_ids(self):
        for f, ident in [('entries.json', 'l1u11_003'),
                         ('entries_nouns_community_20261025.json', 'ind_noun_community_20261026_019')]:
            obj = card(f, ident)
            p = obj['source_provenance']
            self.assertEqual((p['print_continuation_page'],p['print_continuation_pdf_page']), (312, 315))
            self.assertEqual(obj['examples_ar'][0], n('تُقِيمُ أُسْرَتِي فِي مَدِينَةٍ كَبِيرَةٍ.'))
        civil = card('entries_level4_draft_07_08.json','l4draft08_009')
        self.assertIn(n('مَصْدَرٌ صِنَاعِيٌّ'), civil['grammar'][0])
