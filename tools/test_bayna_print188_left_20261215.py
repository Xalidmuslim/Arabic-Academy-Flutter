import json
import unicodedata
import unittest
from pathlib import Path


class Print188LeftTest(unittest.TestCase):
    def test_existing_ids_and_example_continuation(self):
        data = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print188_left_bottom_20261215.json'
        self.assertIn(f'assets/data/{f}', json.loads((data / 'corpus_manifest.json').read_text())['files'])
        condemn, grief = json.loads((data / f).read_text())['entries']
        self.assertEqual(condemn['arabic'], n('شَجَبَ'))
        self.assertEqual(grief['source_provenance']['example_continuation_pdf_page'], 193)
        self.assertTrue(grief['examples_ar'][0].endswith(n('تُوُفِّيَ؛ فَأَثَارَ أَشْجَانِي.')))
        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())['entries'] if e['id'] == ident)
        seed = row('entries_nouns_environment_20261025.json', 'ind_noun_environment_20261026_114')
        self.assertEqual(seed['examples_ar'][0], n('أَخَذْتُ مِنَ الْمَشْتَلِ ثَلَاثَ شَتَلَاتٍ.'))
        various = row('entries_bayna_textbook_v4u04_20261211.json', 'bayna_textbook_v4u04_024')
        self.assertEqual(various['source_provenance']['quran_reference'], '59:14')
        self.assertEqual(various['examples_ar'][0], n('تَحْسَبُهُمْ جَمِيعًا وَقُلُوبُهُمْ شَتَّى'))
        trees = row('entries_bayna_textbook_v2u04_20261210.json', 'bayna_textbook_v2u04_031')
        self.assertEqual(trees['source_provenance']['cross_reference'], n('شَجَرَةٌ'))
        tree = row('entries.json', 'l1u2_023')
        self.assertEqual(tree['source_provenance']['quran_references'], ['36:80', '37:146'])
        self.assertEqual(tree['examples_ar'][1], n('وَأَنْبَتْنَا عَلَيْهِ شَجَرَةً مِنْ يَقْطِينٍ'))
        cheer = row('entries.json', 'l2u02_031')
        self.assertIn(n('فَانْتَصَرَ عَلَى خَصْمِهِ.'), cheer['examples_ar'][1])
