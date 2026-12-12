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
