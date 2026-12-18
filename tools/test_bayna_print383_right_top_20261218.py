import json
import unittest
from pathlib import Path


class Printed383RightTopTest(unittest.TestCase):
    def test_three_weak_forms_and_wedding_context(self):
        root = Path(__file__).resolve().parents[1]
        manifest = json.loads((root / "assets/data/corpus_manifest.json").read_text())
        rows = {}
        for file in manifest["files"]:
            doc = json.loads((root / file).read_text())
            rows.update((r["id"], r) for r in (doc if isinstance(doc, list) else doc["entries"]))
        ids = ("bayna_textbook_v2u12_053", "bayna_print383_right_top_20261218_1997",
               "bayna_print383_right_top_20261218_1998", "bayna_textbook_v3u16_064",
               "bayna_textbook_v3u08_056")
        for ident in ids:
            row = rows[ident]
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (383, 385))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        self.assertEqual(rows[ids[1]]["arabic"], "وَلَى")
        self.assertEqual(rows[ids[2]]["arabic"], "وَلِيَ")
        self.assertIn("printed_quran_excerpt_related_derived_verb", rows[ids[0]]["example_evidence"])
        self.assertEqual(rows[ids[3]]["source_provenance"]["quran_reference"], "26:18")
