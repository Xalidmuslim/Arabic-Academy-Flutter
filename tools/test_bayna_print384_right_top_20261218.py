import json
import unittest
from pathlib import Path


class Printed384RightTopTest(unittest.TestCase):
    def test_five_headwords_and_contexts(self):
        root = Path(__file__).resolve().parents[1]
        rows = {}
        for file in json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]:
            doc = json.loads((root / file).read_text())
            rows.update((r["id"], r) for r in (doc if isinstance(doc, list) else doc["entries"]))
        ids = ("bayna_textbook_v3u11_057", "l1u4_031", "ind_noun_environment_20261026_038",
               "bayna_print384_right_top_20261218_2007", "editorial_verbs_nature_20261025_070")
        for i in ids:
            row = rows[i]
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (384, 386))
            self.assertTrue(p["scan_sha256"].startswith("a2d98cbf"))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        self.assertEqual(len(rows[ids[1]]["additional_meanings_ar"]), 2)
        self.assertIn("رَطْبَةٌ", " ".join(rows[ids[2]]["antonyms"]))
        self.assertEqual(rows[ids[4]]["example_evidence"][-1], "printed_quran_excerpt_related_active_participle")
