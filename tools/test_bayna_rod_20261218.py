import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1]
def n(s):
    return normalize('NFC', s)


class RodPrintEvidence(unittest.TestCase):
    def test_one_card_separates_the_rod_and_the_hook(self):
        manifest = json.loads((ROOT / 'assets/data/corpus_manifest.json').read_text())
        rows = [r for f in manifest['files']
                for r in json.loads((ROOT / f).read_text())['entries']
                if r.get('arabic') == n('سِنَّارَةٌ')]
        row, = rows
        self.assertEqual(row['id'], 'bayna_print183_20261215_001')
        proof = row['source_provenance']
        self.assertEqual((proof['printed_page'], proof['pdf_page']), (183, 187))
        self.assertEqual(proof['printed_headword'], 'سِنَارَة')
        self.assertEqual(proof['printed_nun_shadda'], 'not_established')
        self.assertIn(n('قَصَبَةُ صَيْدٍ'), row['synonyms'])
        self.assertIn(n('شِصٌّ'), row['synonyms'])
        self.assertIn(n('بِمَعْنَى الْخُطَّافِ'), ' '.join(row['grammar']))
        self.assertEqual(row['antonyms'], [])
        self.assertEqual(row['book_references'], [])
        self.assertEqual(row['example_evidence'], [
            'printed_example_educational_shadda_and_case_endings_explicit',
            'editorial_example_rod', 'editorial_example_hook'])
