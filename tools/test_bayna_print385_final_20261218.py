import json
import unittest
from pathlib import Path


class Printed385FinalItemsTest(unittest.TestCase):
    def test_final_item_and_stable_links(self):
        root = Path(__file__).resolve().parents[1]
        assets = root / "assets/data"
        files = json.loads((assets / "corpus_manifest.json").read_text())["files"]
        rows = {}
        for file in files:
            doc = json.loads((root / file).read_text())
            rows.update((r["id"], r) for r in (doc if isinstance(doc, list) else doc["entries"]))
        for i in ("ind_noun_environment_20261026_054", "bayna_print385_right_tail_20261218_2015",
                  "l1u3_024", "l3u02_004"):
            row = rows[i]
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (385, 387))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        self.assertIn("printed_quran_excerpt_related_nisba", rows["bayna_print385_right_tail_20261218_2015"]["example_evidence"])
        self.assertEqual(rows["l3u02_004"]["arabic"].replace("َّ", "َّ"), "يَوْمِيَّاتٌ")
        self.assertTrue(rows["l3u02_004"]["book_references"])
        self.assertIn("l3u16_001", rows)
