import unittest

from test_bayna_print297_20261216 import SCAN, card, n, read


class Print308(unittest.TestCase):
    def test_right_top_inventory_and_quoted_evidence(self):
        fname = 'entries_bayna_print308_right_top_20261216.json'
        self.assertIn(f'assets/data/{fname}', read('corpus_manifest.json')['files'])
        d = read(fname)
        self.assertEqual((d['printed_page'], d['pdf_page'], d['original_scan_sha256']),
                         (308, 311, SCAN))
        self.assertEqual([x['arabic'] for x in d['entries']], list(map(n, 'مَحَقَ مَحْمَلٌ'.split())))
        self.assertEqual(d['entries'][0]['example_evidence'][1], 'printed_quran_full_verse')
        self.assertEqual(d['entries'][0]['source_provenance']['quran_reference'], '2:276')
        self.assertIn(n('مَحْمِلٌ'), d['entries'][1]['grammar'][0])
        tight = card('entries_adjectives_material_20261025.json', 'ind_adjective_material_20261025_097')
        self.assertEqual(tight['examples_ar'][0],
                         n('هُوَ الَّذِي أَنْزَلَ عَلَيْكَ الْكِتَابَ مِنْهُ آيَاتٌ مُحْكَمَاتٌ هُنَّ أُمُّ الْكِتَابِ'))
        self.assertEqual(tight['example_evidence'][0], 'printed_quran_excerpt')
