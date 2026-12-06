import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"assets/data"

class EarlyRecheckPartFour(unittest.TestCase):
    def test_sacrifice_lemma_and_syntax_verb_keep_distinct_evidence(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        verbs = index('entries_bayna_scan_verified_20261112','id')
        raw = index('entries','id')
        overlay = index('reviewed_articles_v1','arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        self.assertIsNone(verbs['bayna_scan_v1_378']['source_provenance']['pdf_page'])
        self.assertIn("دَخَلَ فِي وَقْتِ الضُّحَى", " ".join(verbs['bayna_scan_v1_378']['additional_meanings_ar']))
        noun = raw['l1u16_011']
        self.assertIn('أَضَاحٍ', ' '.join(noun['grammar']))
        self.assertEqual(noun['examples_ar'], [x['ar'] for x in overlay['أُضْحِيَّةٌ']['examples']])
        self.assertEqual(overlay['أُضْحِيَّةٌ']['visual_verification']['pdf_page'],21)
        self.assertIn('عِيدُ الْأَضْحَى',raw['l1u16_012']['collocations'])
        self.assertRegex(ledger,r'أَضْحَى\t[^\n]*\t\tyes\tchecked_2026-12-06')
        self.assertRegex(ledger,r'أُضْحِيَّةٌ\tl1u16_011\t17/21\tyes\tchecked_2026-12-06')
