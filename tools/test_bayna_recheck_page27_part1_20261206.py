import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"assets/data"

class RecheckPageTwentySevenPartOne(unittest.TestCase):
    def test_scoped_wording_preserves_ids_and_marks_printed_examples(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        source=index('entries_bayna_scan_verified_20261114_pages31_33','id')
        lesson=index('entries','id')
        overlay=index('reviewed_articles_v1','arabic')
        ledger=(ROOT/'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        for row, word, count in (
            (source['bayna_scan_20261114_001'],'أَكْثَرَ',3),
            (lesson['l1u13_011'],'أَكَّدَ',2),
            (source['bayna_scan_20261114_008'],'أُكْذُوبَةٌ',1),
            (source['bayna_scan_20261114_002'],'أَكْرَمَ',2),
        ):
            with self.subTest(word=word):
                self.assertEqual(row['arabic'],word)
                reviewed=overlay[word]
                self.assertEqual(reviewed['source_pdf_page'],31)
                self.assertGreaterEqual(len(row['grammar']),2)
                self.assertEqual(row['examples_ar'],[x['ar'] for x in reviewed['examples']])
                self.assertEqual([i for i,x in enumerate(reviewed['examples']) if x.get('provenance')=='printed_source_example'],list(range(count)))
                self.assertRegex(ledger,rf'{word}\t[^\n]*\t27/31\tyes\tchecked_2026-12-06')
        self.assertNotIn('source_provenance',lesson['l1u13_011'])
