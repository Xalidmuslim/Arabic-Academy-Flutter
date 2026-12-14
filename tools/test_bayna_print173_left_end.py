import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint173LeftEndTest(unittest.TestCase):
    def test_existing_precedence_and_three_non_duplicate_headwords(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        first = next(e for e in rows('entries_verbs_social_20261025.json')
                     if e['id'] == 'editorial_verbs_social_20261025_099')
        self.assertEqual(first['source_provenance']['quran_references'], ['20:99', '35:32'])
        self.assertEqual([x['chapter'] for x in first['book_references']], [11])
        self.assertEqual(first['examples_ar'][1], normalize('NFC', 'كَذَلِكَ نَقُصُّ عَلَيْكَ مِنْ أَنْبَاءِ مَا قَدْ سَبَقَ'))
        path = 'entries_bayna_print173_left_end_20261214.json'
        self.assertIn(path, (D / 'corpus_manifest.json').read_text())
        metal, plural, dedicate = rows(path)
        self.assertEqual(metal['source_provenance']['printed_present'], 'يَسْبِكُ')
        self.assertEqual(plural['source_provenance']['cross_reference'], 'سَبِيلٌ')
        self.assertEqual(dedicate['source_provenance']['printed_present'], normalize('NFC', 'يُسَبِّلُ'))
        self.assertNotEqual(plural['arabic'], dedicate['arabic'])
