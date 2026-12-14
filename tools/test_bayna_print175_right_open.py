import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path('assets/data')


class BaynaPrint175RightOpenTest(unittest.TestCase):
    def test_existing_clouds_and_printed_plural_links(self):
        def rows(path):
            return json.loads((D / path).read_text())['entries']
        clouds = next(e for e in rows('entries.json') if e['id'] == 'l1u10_039')
        single = next(e for e in rows('entries_nouns_environment_20261025.json')
                      if e['id'] == 'ind_noun_environment_20261026_010')
        self.assertIn(clouds['book_reference'], clouds['book_references'])
        self.assertEqual(clouds['source_provenance']['cross_reference'], 'سَحَابَةٌ')
        self.assertEqual(single['source_provenance']['quran_references'], ['13:12', '52:44'])
        self.assertEqual(single['examples_ar'][2],
                         normalize('NFC', 'وَإِنْ يَرَوْا كِسْفًا مِنَ السَّمَاءِ سَاقِطًا يَقُولُوا سَحَابٌ مَرْكُومٌ'))
        filename = 'entries_bayna_print175_right_top_20261214.json'
        self.assertIn(filename, (D / 'corpus_manifest.json').read_text())
        self.assertEqual([(e['arabic'], e['source_provenance']['cross_reference'])
                          for e in rows(filename)], [('سُجُونٌ', 'سِجْنٌ'), ('سُحُبٌ', 'سَحَابَةٌ')])
