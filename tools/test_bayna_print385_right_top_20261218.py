import json
import unittest
from pathlib import Path


class Printed385RightTopTest(unittest.TestCase):
    def test_citations_and_distinct_senses(self):
        root = Path(__file__).resolve().parents[1]
        assets = root / "assets/data"
        rows = {}
        for file in json.loads((assets / "corpus_manifest.json").read_text())["files"]:
            doc = json.loads((root / file).read_text())
            rows.update((r["id"], r) for r in (doc if isinstance(doc, list) else doc["entries"]))
        ids = ("bayna_textbook_v3u11_058", "bayna_print385_right_top_20261218_2013",
               "bayna_print385_right_top_20261218_2014", "bayna_textbook_v3u02_039", "bayna_textbook_v1u10_042")
        for i in ids:
            row = rows[i]
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (385, 387))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        self.assertEqual(rows[ids[0]]["source_provenance"]["quran_references"], ["102:5", "15:99"])
        self.assertEqual(rows[ids[-1]]["source_provenance"]["quran_references"], ["39:67", "5:89"])
