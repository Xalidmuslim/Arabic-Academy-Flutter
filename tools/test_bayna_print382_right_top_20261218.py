import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Printed382AlternateCopyTest(unittest.TestCase):
    def test_source_copy_and_textbook_ids(self):
        root = Path(__file__).resolve().parents[1]
        assets = root / "assets/data"
        batch = json.loads((assets / "entries_bayna_print382_right_top_20261218.json").read_text())
        sha = "af6729510f9a1c6076952542909a38859f87a8577cb6171b0b9c17e54c6d94f6"
        self.assertEqual(batch["original_scan_sha256"], sha)
        self.assertEqual((batch["printed_page"], batch["pdf_page"]), (382, 386))
        self.assertEqual([r["arabic"] for r in batch["entries"]],
                         [normalize("NFC", v) for v in ("وُقُوعٌ", "الْوُقُوفُ بِعَرَفَةَ")])
        for file, ident, citation in (("entries_level2_15_16.json", "l2u16_004", "2:24"),
                                     ("entries.json", "l2u01_039", "76:11")):
            data = json.loads((assets / file).read_text())
            row = next(r for r in (data if isinstance(data, list) else data["entries"]) if r["id"] == ident)
            proof = row["source_provenance"]
            self.assertEqual((proof["printed_page"], proof["pdf_page"]), (382, 386))
            self.assertEqual(proof["quran_reference"], citation)
            self.assertEqual(proof["scan_sha256"], sha)
            self.assertEqual(row["example_evidence"][-1], "printed_quran_excerpt")
            self.assertTrue(row["book_references"])
