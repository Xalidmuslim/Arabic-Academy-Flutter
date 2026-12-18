import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Printed382LeftColumnTest(unittest.TestCase):
    def test_left_column_source_copy(self):
        root = Path(__file__).resolve().parents[1]
        assets = root / "assets/data"
        batch = json.loads((assets / "entries_bayna_print382_left_top_20261218.json").read_text())
        sha = "af6729510f9a1c6076952542909a38859f87a8577cb6171b0b9c17e54c6d94f6"
        self.assertEqual(batch["original_scan_sha256"], sha)
        self.assertEqual((batch["printed_page"], batch["pdf_page"]), (382, 386))
        self.assertEqual([r["arabic"] for r in batch["entries"]],
                         [normalize("NFC", v) for v in ("وُكُورٌ", "وِلَادَةٌ", "وَلَجَ")])
        self.assertEqual(batch["entries"][0]["source_provenance"]["cross_reference_to"], "وَكْرٌ")
        self.assertEqual(batch["entries"][2]["source_provenance"]["quran_reference"], "7:40")
        src = json.loads((assets / "entries_nouns_community_20261025.json").read_text())
        row = next(r for r in (src if isinstance(src, list) else src["entries"])
                   if r["id"] == "ind_noun_community_20261026_070")
        self.assertEqual(row["source_provenance"]["quran_reference"], "6:66")
        self.assertEqual(row["example_evidence"][-1], "printed_quran_excerpt")
