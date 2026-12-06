import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
PAGES={"اِخْتِبَارٌ":46,"اِسْتِثْنَاءٌ":48,"اِمْتِحَانٌ":60,"بَيْتٌ":77,"تَحِيَّةٌ":82,"تَعْرِيفٌ":88,"تَمْرِينٌ":94}

class RediscoveredEntries(unittest.TestCase):
    def test_exact_print_pages_without_replacing_existing_ids(self):
        overlay={e["arabic"]:e for e in json.loads((ROOT/"assets/data/reviewed_articles_v1.json").read_text())["entries"]}
        ledger={x[0]:x for x in (l.split("\t") for l in (ROOT/"docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv").read_text().splitlines())}
        for word,page in PAGES.items():
            with self.subTest(word=word):
                proof=overlay[word]["visual_verification"]
                self.assertEqual((proof["printed_page"],proof["pdf_page"]),(page-4,page))
                self.assertEqual(ledger[word][2:], [f"{page-4}/{page}","yes","checked_2026-12-06"])
                if word in ("اِخْتِبَارٌ","اِسْتِثْنَاءٌ","اِمْتِحَانٌ","تَعْرِيفٌ"):
                    self.assertEqual(proof["evidence_scope"],"standalone_verbal_noun_cross_reference")
                self.assertTrue(overlay[word]["examples"])
        self.assertEqual(ledger["بَيْتٌ"][1],"demo1;semantic_polysemy_20261025_008")
        self.assertEqual(ledger["تَحِيَّةٌ"][1],"level1_topic1_001")
