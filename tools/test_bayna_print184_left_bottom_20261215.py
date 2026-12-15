import json
import unittest
import unicodedata
from pathlib import Path


class Print184LeftBottomTest(unittest.TestCase):
    def test_exact_printed_spans_and_next_page(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print184_left_bottom_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        strap, future, entice = json.loads((d/f).read_text())['entries']
        self.assertEqual(strap['arabic'], n('سَوْطٌ'))
        self.assertEqual(future['arabic'], n('سَوْفَ'))
        self.assertTrue(future['examples_ar'][0].endswith(n('فَسَوْفَ نُعَذِّبُهُ')))
        self.assertEqual(entice['examples_ar'][1], n('وَكَذَلِكَ سَوَّلَتْ لِي نَفْسِي'))
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        market = row('entries.json','l1u9_017')
        self.assertEqual(market['source_provenance']['quran_reference'], '25:7')
        self.assertTrue(market['examples_ar'][1].endswith(n('فِي الْأَسْوَاقِ')))
        self.assertTrue(any(x.get('printed_glossary_page') == 475 for x in market['book_references']))
        shape = row('entries_practical_crafts_20261025.json','editorial_crafts_20261025_057')
        self.assertEqual(shape['source_provenance']['example_continuation_printed_page'], 185)
        self.assertEqual(shape['examples_ar'][1], n('سَوَّى الْفَلَّاحُ أَرْضَهُ قَبْلَ أَنْ يَزْرَعَهَا.'))
