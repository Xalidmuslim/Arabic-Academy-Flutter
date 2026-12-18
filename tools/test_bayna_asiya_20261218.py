import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1]
def n(s):
    return normalize('NFC', s)


class AssiyaVocalization(unittest.TestCase):
    def test_examples_are_attributed_without_certifying_printed_masdar(self):
        def row(filename, key, value):
            data = json.loads((ROOT / 'assets/data' / filename).read_text())
            return next(e for e in data['entries'] if e.get(key) == value)

        raw = row('entries_bayna_scan_verified_20261112.json', 'id', 'bayna_scan_v1_300')
        overlay = row('reviewed_articles_v1.json', 'arabic', 'أَسِيَ')
        proof = raw['visual_verification']
        self.assertEqual(proof, overlay['visual_verification'])
        self.assertEqual(proof['printed_masdar_lettering'], 'إسيا')
        self.assertIn('pending', proof['masdar_resolution'])
        self.assertEqual(proof['examples_status'], 'printed_and_editorial_examples_i3rab_reviewed')
        self.assertIn(n('أَسًى'), raw['grammar'][1])
        self.assertIn(n('أَسًا'), raw['grammar'][1])
        self.assertIn(n('أَسْيَانُ'), raw['grammar'][2])
        self.assertEqual(raw['examples_ar'], [e['ar'] for e in overlay['examples']])
        self.assertIn(n('أَسِيَ عَلَيْهِ وَلَهُ.'), raw['examples_ar'])
        self.assertEqual(raw['example_evidence'], ['editorial_example_i3rab_reviewed',
            'printed_quran_excerpt_5_68', 'printed_government_example_i3rab_reviewed'])
        self.assertEqual(raw['book_references'], [])
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        self.assertIn('أَسِيَ\tbayna_scan_v1_300\t14/18\tyes\tpending\n', ledger)
