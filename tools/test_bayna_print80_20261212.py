import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class Printed80Test(unittest.TestCase):
    def test_right_opening_preserves_ids_and_examples(self):
        for file, entry_id, word in [
            ("entries_level3_03_04.json", "l3u03_018", "تُرَاثٌ"),
            ("entries_bayna_textbook_v2u05_20261210.json", "bayna_textbook_v2u05_017", "تَرَاوَحَ"),
            ("entries_bayna_textbook_v4u03_20261211.json", "bayna_textbook_v4u03_013", "تَرِبَ"),
            ("entries_level2_15_16.json", "l2u15_003", "تُرْبَةٌ"),
        ]:
            with self.subTest(entry_id=entry_id):
                row = next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
                src = row["source_provenance"]
                self.assertEqual(row["arabic"], N(word))
                self.assertEqual((src["printed_page"], src["pdf_page"]), (80, 84))
                self.assertTrue(row["book_references"])
                self.assertIn("printed_source_example", row["example_evidence"])
                self.assertIn("editorial_example_i3rab_reviewed", row["example_evidence"])
                if entry_id == "l3u03_018":
                    self.assertIn(N("التَّاءُ بَدَلٌ مِنَ الْوَاوِ"), row["grammar"][0])
                    self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura89-aya19.html", row["sources"])
                if entry_id == "bayna_textbook_v4u03_013":
                    self.assertIn(N("ذَا مَتْرَبَةٍ"), row["examples_ar"][1])
                    self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura90-aya16.html", row["sources"])

    def test_right_column_ends_with_the_verified_printed_and_editorial_distinctions(self):
        rows = json.loads((D / "entries_bayna_print80_20261212.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows[:3]], list(map(N, ["تَرَبَّصَ", "تَرَتَّبَ", "تَرْتِيلٌ"])))
        self.assertEqual(rows[0]["example_evidence"], ["printed_source_example"] * 3)
        self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura2-aya228.html", rows[0]["sources"])
        self.assertIn(N("حِرْمَانُكَ"), rows[1]["examples_ar"][0])
        self.assertEqual(rows[2]["example_evidence"], ["editorial_example_i3rab_reviewed"])
        base = json.loads((D / "entries.json").read_text())["entries"]
        verb = next(row for row in base if row["id"] == "l2u03_042")
        noun = next(row for row in base if row["id"] == "l1u7_018")
        self.assertEqual(verb["source_provenance"]["printed_verbal_noun_as_given"], N("تَرْبِيَةً"))
        self.assertIn(N("تَرَبٍّ"), verb["grammar"][0])
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("تَرَبَّى"))
        self.assertIn(N("رَبَّى يُرَبِّي تَرْبِيَةً"), noun["grammar"][0])
        translation = next(r for r in json.loads((D / "entries_level2_07_08.json").read_text())["entries"] if r["id"] == "l2u07_032")
        self.assertEqual(translation["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"] * 3)
