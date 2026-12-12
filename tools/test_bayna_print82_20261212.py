import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class Printed82Test(unittest.TestCase):
    def test_right_opening_preserves_the_two_printed_examples_and_both_cross_references(self):
        rows = json.loads((D / "entries_bayna_print82_20261212.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows[:2]], list(map(N, ["تَشَاجَرَ", "تَشَبَّثَ"])))
        self.assertEqual(rows[0]["examples_ar"], list(map(N, [
            "وَقَعَ خِلَافٌ بَيْنَ الشَّرِيكَيْنِ فَتَشَاجَرَا.",
            "لَا تَتَشَاجَرْ مَعَ أَخِيكَ وَابْحَثْ لَهُ عَنْ عُذْرٍ.",
        ])))
        self.assertEqual(rows[1]["examples_ar"][0], N("تَشَبَّثَ الطِّفْلُ بِثِيَابِ أُمِّهِ عِنْدَ خُرُوجِهَا مِنَ الْمَنْزِلِ."))
        for file, entry_id, cross_ref in [
            ("entries_nouns_sports_recreation_20261026.json", "editorial_sports_20261026_025", "شَجَّعَ"),
            ("entries_level4_draft_05_06.json", "l4draft06_001", "شَرَّعَ"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                self.assertEqual(row["source_provenance"]["cross_reference"], N(cross_ref))
                self.assertEqual(row["source_provenance"]["pdf_page"], 86)
                self.assertNotIn("printed_source_example", row["example_evidence"])
        base = json.loads((D / "entries_advanced_verbs_20261025.json").read_text())["entries"]
        branch = next(r for r in base if r["id"] == "l4independent_20261025_b_025")
        self.assertEqual(branch["examples_ar"][0], N("تَشَعَّبَتْ بِنَا الطُّرُقُ فَلَا نَدْرِي فِي أَيِّهَا نَسِيرُ."))
