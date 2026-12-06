import json
import unicodedata
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"assets/data"

class RecheckPageTwentyNineLeft(unittest.TestCase):
    def test_scoped_wording_preserves_ids_and_marks_printed_examples(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file+'.json')).read_text())['entries']}
        scan=index('entries_bayna_scan_verified_20261114_pages31_33','id')
        l2=index("entries_level2_11_12","id")
        l3=index("entries_level3_15_16","id")
        society=index("entries_daily_society_20261025","id")
        nation=index("entries_level2_09_10","id")
        overlay=index('reviewed_articles_v1','arabic')
        ledger=(ROOT/'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        for row, word, count in (
            (scan["bayna_scan_20261114_007"],"إِمَامٌ",3),
            (l2["l2u11_023"],"أَمَانَةٌ",3),
            (nation["l2u09_008"],"أُمَّةٌ",3),
        ):
            with self.subTest(word=word):
                self.assertEqual(row['arabic'],word)
                reviewed=overlay[word]
                self.assertEqual(reviewed['source_pdf_page'],33)
                self.assertGreaterEqual(len(row['grammar']),2)
                self.assertEqual(row['examples_ar'],[x['ar'] for x in reviewed['examples']])
                self.assertEqual([i for i,x in enumerate(reviewed['examples']) if x.get('provenance')=='printed_source_example'],list(range(count)))
        ids="l2u11_023;l3u15_006;editorial_daily_society_20261025_078"
        self.assertIn(f"أَمَانَةٌ\t{ids}\t29/33\tyes\tchecked_2026-12-06",ledger)
        self.assertIn("أُمَّةٌ\tl2u09_008\t29/33\tyes\tchecked_2026-12-06",ledger)
        self.assertIn("إِمَامٌ\tbayna_scan_20261114_007\t29/33\tyes\tchecked_2026-12-06",ledger)
        for row in (l3['l3u15_006'],society['editorial_daily_society_20261025_078']):
            self.assertEqual(row['arabic'],'أَمَانَةٌ')
            self.assertIn(unicodedata.normalize("NFC","مَسْؤُولِيَّةٌ")," ".join(row['additional_meanings_ar']))
