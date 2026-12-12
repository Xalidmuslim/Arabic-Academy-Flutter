import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class Printed81Test(unittest.TestCase):
    def test_right_opening_preserves_the_textbook_id_and_the_precise_citations(self):
        rows = json.loads((D / "entries_bayna_print81_20261212.json").read_text())["entries"]
        self.assertEqual(
            [x["arabic"] for x in rows[:4]],
            list(map(N, ["تَزَوَّدَ", "تَسَاءَلَ", "تَسَتَّرَ", "تَسَحَّرَ"])),
        )
        for row in rows:
            src = row["source_provenance"]
            self.assertEqual((src["printed_page"], src["pdf_page"]), (81, 85))
        self.assertEqual(rows[0]["examples_ar"][-1], N("﴿وَتَزَوَّدُوا فَإِنَّ خَيْرَ الزَّادِ التَّقْوَى﴾"))
        self.assertEqual(rows[1]["examples_ar"][-1], N("﴿عَمَّ يَتَسَاءَلُونَ﴾"))
        self.assertEqual(rows[3]["source_provenance"]["hadith_examples_status"], "printed_excerpt_verified_against_bukhari_1923")
        base = json.loads((D / "entries.json").read_text())["entries"]
        row = next(r for r in base if r["id"] == "l1u11_020")
        self.assertTrue(row["book_references"])
        self.assertEqual(row["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"])
        self.assertIn("https://sunnah.com/abudawud:2050", row["sources"])
