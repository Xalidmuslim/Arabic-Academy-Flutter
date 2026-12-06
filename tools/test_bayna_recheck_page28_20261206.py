import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"assets/data"

class RecheckPageTwentyEight(unittest.TestCase):
    def test_scoped_wording_preserves_ids_and_marks_printed_examples(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file+'.json')).read_text())['entries']}
        scan=index('entries_bayna_scan_verified_20261114_pages31_33','id')
        home=index('entries_verbs_home_20261025','id')
        overlay=index('reviewed_articles_v1','arabic')
        ledger=(ROOT/'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        for row, word, count in (
            (scan['bayna_scan_20261114_003'],'أَلْغَى',1),
            (scan['bayna_scan_20261114_004'],'أَلْفٌ',2),
            (scan['bayna_scan_20261114_009'],'أُلْفَةٌ',1),
            (home['editorial_verbs_home_20261025_077'],'أَلْقَى',3),
            (scan['bayna_scan_20261114_011'],'أَلْهَمَ',1),
            (scan['bayna_scan_20261114_010'],'أَلِيمٌ',1),
        ):
            with self.subTest(word=word):
                self.assertEqual(row['arabic'],word)
                reviewed=overlay[word]
                self.assertEqual(reviewed['source_pdf_page'],32)
                self.assertGreaterEqual(len(row['grammar']),2)
                self.assertEqual(row['examples_ar'],[x['ar'] for x in reviewed['examples']])
                self.assertEqual([i for i,x in enumerate(reviewed['examples']) if x.get('provenance')=='printed_source_example'],list(range(count)))
                self.assertIn(f"{word}\t{row['id']}\t28/32\tyes\tchecked_2026-12-06",ledger)
        self.assertIn("أَلْفَى",home['editorial_verbs_home_20261025_077']['usage_note_ar'])
        self.assertIn("مُفْعِلٍ",''.join(scan['bayna_scan_20261114_010']['grammar']))
