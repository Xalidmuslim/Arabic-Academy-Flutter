import json
from pathlib import Path
import unittest
from unicodedata import normalize

class BaynaPrint177RightBottom(unittest.TestCase):
    def test_exact_quote_and_existing_textbook_reference(self):
        manifest = Path('assets/data/corpus_manifest.json').read_text()
        path = 'assets/data/entries_bayna_print177_right_bottom_20261214.json'
        self.assertIn(path, manifest)
        night, unit = json.loads(Path(path).read_text())['entries']
        self.assertEqual(night['arabic'], 'سُرًى')
        self.assertEqual(night['examples_ar'][0], normalize('NFC', 'سُبْحَانَ الَّذِي أَسْرَى بِعَبْدِهِ لَيْلًا'))
        self.assertEqual(night['source_provenance']['quran_reference'], '17:1')
        self.assertEqual(unit['arabic'], normalize('NFC','سَرِيَّةٌ'))
        self.assertTrue(all(not x['book_references'] for x in (night, unit)))
        joy = next(x for x in json.loads(Path('assets/data/entries.json').read_text())['entries'] if x['id']=='l1u14_014')
        self.assertEqual(joy['source_provenance']['cross_reference'], normalize('NFC','سَرَّ'))
        self.assertEqual(joy['book_references'][0]['printed_glossary_position'], 28)
