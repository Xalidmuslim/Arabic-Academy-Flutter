import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint173RightMiddleTest(unittest.TestCase):
    def test_cross_references_and_sleep_quotation(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        swim = next(e for e in rows('entries.json') if e['id'] == 'l2u02_018')
        self.assertIn(swim['book_reference'], swim['book_references'])
        self.assertEqual(swim['source_provenance']['cross_reference'], 'سَبَحَ')
        new_path = 'entries_bayna_print173_right_middle_20261214.json'
        self.assertIn(new_path, (D / 'corpus_manifest.json').read_text())
        items = rows(new_path)
        self.assertEqual([e['arabic'] for e in items], [normalize('NFC', s) for s in
            ('سَبَائِكُ', 'سُبَاتٌ', 'سِبَاعٌ', 'سِبَاقٌ')])
        self.assertEqual([items[i]['source_provenance']['cross_reference'] for i in [0, 2, 3]],
                         ['سَبِيكَةٌ', 'سَبُعٌ', 'سَابَقَ'])
        self.assertEqual(items[1]['source_provenance']['quran_reference'], '78:9')
        self.assertEqual(items[1]['examples_ar'][0], normalize('NFC', 'وَجَعَلْنَا نَوْمَكُمْ سُبَاتًا'))
