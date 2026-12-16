import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print311Right(unittest.TestCase):
    def test_inventory_and_scan_scope(self):
        fname = 'entries_bayna_print311_right_20261216.json'
        obj = read(fname)
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        self.assertEqual((obj['printed_page'], obj['pdf_page'], obj['print_column'], obj['original_scan_sha256']),
                         (311, 314, 'right', SCAN))
        self.assertEqual([x['arabic'] for x in obj['entries']],
                         list(map(n, 'مَدْفِنٌ مِدْفَأَةٌ مِدْفَعٌ مَدْفُونٌ مُدْقِعٌ مُدَلَّلٌ'.split())))
        self.assertIn(n('مَدَافِئُ'), obj['entries'][1]['grammar'][0])
        self.assertIn(n('مَجْرَى الْمَاءِ'), obj['entries'][2]['usage_note_ar'])
        self.assertNotIn(n('الْأَنْدَلُسِ'), ''.join(obj['entries'][2]['examples_ar']))
        self.assertEqual(obj['entries'][4]['example_evidence'][1], 'printed_hadith_excerpt')

    def test_distinct_civil_antonyms(self):
        towns = card('entries_bayna_textbook_v2u04_20261210.json','bayna_textbook_v2u04_045')
        civil = card('entries_bayna_textbook_v3u03_20261210.json','bayna_textbook_v3u03_037')
        self.assertEqual(towns['source_provenance']['cross_reference'], n('مَدِينَةٌ'))
        self.assertEqual(civil['source_provenance']['print_continuation_column'], 'left')
        self.assertIn(n('قَرَوِيٌّ'), civil['antonyms'][0])
        self.assertIn(n('عَسْكَرِيٌّ'), civil['antonyms'][1])
        self.assertIn(n('الْعَسْكَرِيِّينَ'), civil['examples_ar'][2])
