import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print312Right(unittest.TestCase):
    def test_slaughterhouse_is_distinct_from_massacre(self):
        fname = 'entries_bayna_print312_right_20261216.json'
        obj = read(fname)
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column'], obj['original_scan_sha256']),
                         (312, 315, 'right', SCAN))
        self.assertEqual([x['arabic'] for x in obj['entries']], list(map(n, 'مَذْبَحٌ مَذْبَحَةٌ'.split())))
        self.assertIn(n('مَسْلَخٌ'), obj['entries'][0]['synonyms'][0])
        self.assertIn(n('مَجْزَرَةٌ'), obj['entries'][1]['synonyms'][0])

    def test_receiver_person_and_hamza_are_not_conflated(self):
        radio = card('entries_bayna_textbook_v2u16_20261210.json', 'bayna_textbook_v2u16_047')
        announcer = card('entries_nouns_community_20261025.json', 'ind_noun_community_20261026_132')
        person = card('entries_bayna_textbook_v4u03_20261211.json', 'bayna_textbook_v4u03_057')
        self.assertIn(n('الِاسْتِقْبَالِ'), radio['usage_note_ar'])
        self.assertNotEqual(radio['arabic'], announcer['arabic'])
        self.assertEqual(announcer['source_provenance']['printed_page'], 312)
        self.assertEqual(person['source_provenance']['cross_reference'], n('اِمْرُؤٌ'))
        for f, ident in [('entries.json', 'l1u3_021'), ('entries_practical_home_20261025.json', 'editorial_home_20261025_015')]:
            mirror = card(f, ident)
            self.assertIn(n('مَرَاءٍ'), mirror['grammar'][0])
            self.assertIn(n('مَرَايَا'), mirror['grammar'][0])
            self.assertEqual(mirror['source_provenance']['printed_page'], 312)
