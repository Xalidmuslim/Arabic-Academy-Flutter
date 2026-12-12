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

    def test_right_column_ends_with_the_five_existing_ids(self):
        for file, entry_id, cross_ref in [
            ("entries_bayna_textbook_v4u08_20261211.json", "bayna_textbook_v4u08_021", None),
            ("entries.json", "level1_topic1_020", "دَرَّبَ"),
            ("entries_bayna_textbook_v2u12_20261210.json", "bayna_textbook_v2u12_017", "دَرَّسَ"),
            ("entries_bayna_textbook_v2u16_20261210.json", "bayna_textbook_v2u16_020", "دَفَّأَ"),
            ("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_021", None),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                src = row["source_provenance"]
                self.assertEqual((src["printed_page"], src["pdf_page"]), (79, 83))
                if cross_ref:
                    self.assertEqual(src["cross_reference"], N(cross_ref))
                    self.assertNotIn("printed_source_example", row["example_evidence"])
                else:
                    self.assertEqual(row["example_evidence"][0], "printed_source_example")
                if entry_id == "editorial_verbs_nature_20261025_021":
                    self.assertIn(N("اسْتُخْرِجَ النَّفْطُ"), row["examples_ar"][1])
                    self.assertIn(N("نَائِبُ فَاعِلٍ"), row["usage_note_ar"])

    def test_left_column_has_separate_headwords_and_checked_citations(self):
        self.assertEqual(
            [x["arabic"] for x in self.rows[6:]],
            list(map(N, ["تَدْفِيقٌ", "تَدَهْوَرَ", "تَدَيُّنٌ", "تَدَيَّنَ", "تَذَمَّرَ", "تُرَابٌ"])),
        )
        self.assertNotEqual(self.rows[8]["id"], self.rows[9]["id"])
        self.assertEqual(self.rows[8]["source_provenance"]["cross_reference"], N("تَدَيَّنَ"))
        self.assertIn(N("تِرْبَانٌ"), self.rows[-1]["grammar"][0])
        self.assertIn("https://sunnah.com/abudawud:5116", self.rows[-1]["sources"])
        self.assertIn(N("وَيَقُولُ الْكَافِرُ يَا لَيْتَنِي كُنْتُ تُرَابًا"), self.rows[-1]["examples_ar"][1])
        for file, entry_id in [
            ("entries_bayna_textbook_v1u13_20261209.json", "bayna_textbook_v1u13_008"),
            ("entries_level3_15_16.json", "l3u16_030"),
            ("entries.json", "l1u13_003"),
            ("entries_bayna_textbook_v3u14_20261207.json", "bayna_textbook_v3u14_020"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                self.assertEqual(row["source_provenance"]["printed_page"], 79)
                self.assertTrue(row["book_references"])
