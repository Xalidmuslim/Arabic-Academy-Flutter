import json
import unittest
import unicodedata
from pathlib import Path


class Print186LeftTest(unittest.TestCase):
    def test_links_and_cross_page_examples(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print186_left_top_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        sheep = row('entries_bayna_textbook_v3u10_20261210.json','bayna_textbook_v3u10_032')
        self.assertIn(n('النَّعْجَةُ'), sheep['additional_meanings_ar'][0])
        self.assertEqual(row(f,'bayna_print186_20261215_010')['arabic'], n('شَاخَ'))
        truck = row('entries_nouns_transport_20261025.json','ind_noun_transport_20261026_079')
        self.assertTrue(truck['examples_ar'][0].startswith(n('تُنْقَلُ الْحُبُوبُ')))
        moustache = row('entries_bayna_textbook_v4u10_20261211.json','bayna_textbook_v4u10_023')
        self.assertIn(n('الشَّوَارِبِ'), moustache['examples_ar'][0])
        share = row('entries_level2_07_08.json','l2u08_027')
        self.assertEqual(share['source_provenance']['example_continuation_pdf_page'], 191)
        self.assertTrue(share['examples_ar'][0].endswith(n('فِي غَزْوَةِ تَبُوكَ.')))
        self.assertEqual(row('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_098')['arabic'], n('شَارَكَ'))
