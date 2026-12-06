import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"assets/data"
STATUS="existing_corpus_editorial_enrichment_final_i3rab_review_no_print_attribution"


class EducationNoPrintTest(unittest.TestCase):
    def test_existing_articles_are_verified_without_book_attribution(self):
        overlay={e["arabic"]:e for e in json.loads((DATA/"reviewed_articles_v1.json").read_text())["entries"]}
        lines=(ROOT/"docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv").read_text().splitlines()
        for word in ("اِخْتِبَارٌ","اِمْتِحَانٌ","اِسْتِثْنَاءٌ"):
            with self.subTest(word=word):
                e=overlay[word]
                self.assertEqual(e["source_text_status"],STATUS)
                self.assertNotIn("source_pdf_page",e)
                self.assertNotIn("visual_verification",e)
                self.assertGreaterEqual(len(e["definition"]),2)
                self.assertTrue(e["synonyms"])
                self.assertTrue(any(x.startswith(word+"\t") and x.endswith("\t\tyes\tchecked_2026-12-06") for x in lines))

    def test_usage_example_corrected_without_changing_id(self):
        raw=json.loads((DATA/"entries_advanced_communication_20261025.json").read_text())["entries"]
        row=next(e for e in raw if e["id"]=="editorial_communication_20261025_012")
        self.assertIn("تَنْطَبِقُ",row["examples_ar"][0])
