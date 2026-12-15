import json
import unittest
import unicodedata
from pathlib import Path


class Print183RightBottomTest(unittest.TestCase):
    def test_examples_are_not_misattributed_across_the_two_columns(self):
        d = Path('assets/data')
        n = lambda s: unicodedata.normalize('NFC', s)
        f = 'entries_bayna_print183_right_bottom_20261215.json'
        self.assertIn(f, (d/'corpus_manifest.json').read_text())
        support, nisba = json.loads((d/f).read_text())['entries']
        self.assertEqual(support['arabic'], n('سَنَدَ'))
        self.assertIn(n('يَسْنُدُ'), support['grammar'][0])
        self.assertIn(n('السُّلَّمَ عَلَى الْحَائِطِ'), support['examples_ar'][0])
        self.assertEqual(nisba['arabic'], n('سُنِّيٌّ'))
        self.assertTrue(nisba['examples_ar'][0].endswith(n('فَاعْلَمْ أَنَّهُ سُنِّيٌّ.')))
        def row(file, id):
            return next(e for e in json.loads((d/file).read_text())['entries'] if e['id'] == id)
        opportunity = row('entries_bayna_textbook_v3u06_20261210.json', 'bayna_textbook_v3u06_031')
        self.assertEqual(opportunity['source_provenance']['printed_page'], 183)
        self.assertEqual(opportunity['book_references'][0]['printed_glossary_page'], 174)
        custom = row('entries_bayna_textbook_v4u10_20261211.json', 'bayna_textbook_v4u10_021')
        self.assertEqual(custom['source_provenance']['cross_reference'], n('سُنَّةٌ'))
        self.assertNotIn('printed_source_example', custom['example_evidence'])
