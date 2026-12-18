import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Printed382FinalHeadwordsTest(unittest.TestCase):
    def test_distinct_forms_preserve_records_and_scan(self):
        root = Path(__file__).resolve().parents[1]
        files = json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]
        rows = {}
        for file in files:
            doc = json.loads((root / file).read_text())
            rows.update((r["id"], r) for r in (doc if isinstance(doc, list) else doc["entries"]))
        ids = ("l2u16_034", "l1u2_024", "l1u2_033", "bayna_print382_left_tail_20261218_1995",
               "bayna_print382_left_tail_20261218_1996")
        for ident, expected in zip(ids, ("وَلَّدَ", "وَلَدٌ", "وَلَدَ", "وَلِعَ", "وَلَغَ")):
            row = rows[ident]
            self.assertEqual(normalize("NFC", row["arabic"]), normalize("NFC", expected))
            proof = row["source_provenance"]
            self.assertEqual((proof["printed_page"], proof["pdf_page"], proof["scan_copy"]),
                             (382, 386, "KTB_0126132"))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        self.assertNotEqual(rows["bayna_textbook_v3u16_063"]["arabic"], rows["l1u2_033"]["arabic"])
        self.assertEqual(rows["l1u2_024"]["source_provenance"]["quran_reference"], "4:11")
        self.assertEqual(rows["l1u2_033"]["source_provenance"]["quran_reference"], "112:3")
