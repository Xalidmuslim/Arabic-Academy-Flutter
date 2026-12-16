import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print306(unittest.TestCase):
    def test_right_top_inventory_and_quoted_evidence(self):
        fname = 'entries_bayna_print306_right_top_20261216.json'
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        d = read(fname)
        self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                         (306, 309, SCAN))
        self.assertEqual([x['arabic'] for x in d['entries']], [n('مَجْنُونٌ')])
        self.assertEqual(d['entries'][0]['examples_ar'], [n('وَمَا صَاحِبُكُمْ بِمَجْنُونٍ')])
        self.assertEqual(d['entries'][0]['source_provenance']['quran_reference'], '81:22')
        plural = card('entries_bayna_print305_left_20261216.json', 'bayna_print305_left_20261216_1175')
        self.assertEqual(plural['source_provenance']['cross_reference'], d['entries'][0]['arabic'])
        orig = card('entries_level3_11_12.json', 'l3u11_019')
        self.assertIn(n('مَعْلُومٌ'), orig['antonyms'])
        self.assertEqual(orig['source_provenance']['printed_page'], 306)

    def test_right_tail_inventory_and_meanings(self):
        fname = 'entries_bayna_print306_right_tail_20261216.json'
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        d = read(fname)
        self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                         (306, 309, SCAN))
        self.assertEqual([x['arabic'] for x in d['entries']], list(map(n, 'مَحَا مَحَارِمُ'.split())))
        self.assertEqual(d['entries'][1]['source_provenance']['continuation_column'], 'left')
        self.assertEqual(d['entries'][1]['source_provenance']['cross_reference'], n('مَحْرَمٌ'))
        glorious = card('entries_bayna_textbook_v4u04_20261211.json', 'bayna_textbook_v4u04_040')
        self.assertEqual(glorious['source_provenance']['quran_references'], ['11:73', '85:21'])
        self.assertEqual(glorious['example_evidence'][:3],
                         ['printed_quran_excerpt', 'printed_source_example', 'printed_quran_full_verse'])

    def test_left_inventory_and_quoted_evidence(self):
        for part, words in [('top', 'مَحَاسِنُ مَحَاصِيلُ مُحَاكَمَةٌ مَحَالَةٌ'),
                            ('tail', 'مُحَاوَرَةٌ')]:
            fname = f'entries_bayna_print306_left_{part}_20261216.json'
            self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
            d = read(fname)
            self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                             (306, 309, SCAN))
            self.assertEqual([x['arabic'] for x in d['entries']], list(map(n, words.split())))
        like = card('entries_bayna_textbook_v3u12_20261210.json', 'bayna_textbook_v3u12_046')
        self.assertEqual(like['examples_ar'][2], n('وَأَلْقَيْتُ عَلَيْكَ مَحَبَّةً مِنِّي'))
        self.assertEqual(like['example_evidence'][2], 'printed_quran_excerpt')
        self.assertEqual(like['source_provenance']['quran_reference'], '20:39')
        loved = card('entries_bayna_textbook_v2u08_20261210.json', 'bayna_textbook_v2u08_039')
        self.assertIn(n('مَكْرُوهٌ'), loved['antonyms'])
        lawyer = card('entries_nouns_community_20261025.json', 'ind_noun_community_20261026_167')
        self.assertEqual(lawyer['arabic'], n('مُحَامٍ'))
