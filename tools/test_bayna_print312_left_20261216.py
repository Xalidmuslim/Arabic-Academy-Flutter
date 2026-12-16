import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print312Left(unittest.TestCase):
    def test_inventory_and_quran_excerpt(self):
        fname = 'entries_bayna_print312_left_20261216.json'
        obj = read(fname)
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column'], obj['original_scan_sha256']),
                         (312, 315, 'left', SCAN))
        self.assertEqual([x['arabic'] for x in obj['entries']],
                         list(map(n, 'مَرْأَةٌ مَرْئِيَّاتٌ مِرَاءٌ مُرَابِطٌ مَرَاتِبُ مَرَافِئُ مَرَاكِبُ مُرَبٍّ'.split())))
        self.assertEqual(obj['entries'][0]['source_provenance']['cross_reference'], n('اِمْرَأَةٌ'))
        self.assertEqual(obj['entries'][2]['examples_ar'][1], n('فَلَا تُمَارِ فِيهِمْ إِلَّا مِرَاءً ظَاهِرًا'))
        self.assertEqual(obj['entries'][2]['example_evidence'][1], 'printed_quran_excerpt')
        self.assertEqual(obj['entries'][5]['source_provenance']['cross_reference'], n('مَرْفَأٌ'))

    def test_old_senses_and_distinct_plural_references(self):
        body = card('entries_bayna_textbook_v4u10_20261211.json','bayna_textbook_v4u10_033')
        self.assertEqual(body['source_provenance']['cross_reference'], n('مِرْفَقٌ'))
        self.assertIn(n('الْمَدْرَسَةِ'), body['examples_ar'][0])
        review = card('entries_nouns_health_20261025.json','ind_noun_health_20261025_116')
        self.assertIn(n('مُرَاجَعَتَهُ'), review['examples_ar'][0])
        self.assertIn(n('الْمَخْطُوطَةِ'), review['examples_ar'][1])
