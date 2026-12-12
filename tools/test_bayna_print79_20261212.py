import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda value: unicodedata.normalize("NFC", value)


class Printed79Test(unittest.TestCase):
    def setUp(self):
        self.path = "assets/data/entries_bayna_print79_20261212.json"
        self.rows = json.loads((D / Path(self.path).name).read_text())["entries"]

    def test_right_opening_and_variant_are_not_duplicated(self):
        self.assertIn(self.path, json.loads((D / "corpus_manifest.json").read_text())["files"])
        self.assertEqual(
            [x["arabic"] for x in self.rows[:6]],
            list(map(N, ["تُخْمَةٌ", "تَخْمِينٌ", "تَدَاعَى", "تَدْبِيرٌ", "تَدَخُّلٌ", "تَدَخَّلَ"])),
        )
        self.assertIn(N("تُخَمَةٌ"), self.rows[0]["usage_note_ar"])
        for row in self.rows:
            src = row["source_provenance"]
            self.assertEqual((src["printed_page"], src["pdf_page"]), (79, 83))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))

    def test_cross_references_and_printed_hadith_variants_are_distinct(self):
        for i, ref in [(1, "خَمَّنَ"), (3, "دَبَّرَ"), (4, "تَدَخَّلَ")]:
            row = self.rows[i]
            self.assertEqual(row["source_provenance"]["cross_reference"], N(ref))
            self.assertEqual(row["example_evidence"], ["editorial_example_i3rab_reviewed"])
        row = self.rows[2]
        self.assertIn("https://sunnah.com/muslim:2586a", row["sources"])
        self.assertIn("https://sunnah.com/abudawud:4297", row["sources"])
        self.assertIn(N("كَمَا تَتَدَاعَى الْأَكَلَةُ عَلَى قَصْعَتِهَا"), row["examples_ar"][1])
        self.assertEqual(
            row["source_provenance"]["hadith_examples_status"],
            "printed_excerpts_not_verbatim_hadith_versions",
        )

    def test_smoking_preserves_textbook_id_and_separates_examples(self):
        rows = json.loads((D / "entries_bayna_textbook_v4u01_20261210.json").read_text())["entries"]
        row = next(r for r in rows if r["id"] == "bayna_textbook_v4u01_023")
        self.assertEqual(row["arabic"], N("تَدْخِينٌ"))
        self.assertTrue(row["book_references"])
        self.assertEqual(row["source_provenance"]["printed_page"], 79)
        self.assertEqual(row["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"] * 2)
