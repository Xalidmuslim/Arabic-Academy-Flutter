import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def normalized(value):
    return unicodedata.normalize("NFC", value)

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage322RightTop(unittest.TestCase):
    def test_death_entry_keeps_the_exact_printed_hadith_slice(self):
        x = entry("entries_bayna_print322_right_top_20261217.json", "bayna_print322_right_top_20261217_1311")
        self.assertEqual(x["source_provenance"]["printed_page"], 322)
        self.assertEqual(x["source_provenance"]["pdf_page"], 325)
        self.assertEqual(x["examples_ar"][2], normalized("وَفِعْلُ الْمَعْرُوفِ يَقِي مَصَارِعَ السُّوءِ."))
        self.assertEqual(x["example_evidence"][2], "printed_hadith_excerpt_source_located")
        self.assertIn("https://dorar.net/h/AQ4m4YQJ/osoul", x["sources"])

    def test_bank_drain_and_expenses_keep_their_verified_identities(self):
        x = entry("entries.json", "l2u04_019")
        self.assertEqual(x["arabic"], "مَصْرِفٌ")
        self.assertTrue(any("الْمِيَاهُ" in t for t in x["additional_meanings_ar"]))
        self.assertTrue(any(r["chapter"] == 4 for r in x["book_references"]))
        self.assertEqual(x["examples_ar"][0], normalized("تَنْبَعِثُ رَائِحَةٌ كَرِيهَةٌ مِنْ مَصْرِفِ الْمِيَاهِ."))
        x = entry("entries_daily_society_20261025.json", "editorial_daily_society_20261025_046")
        self.assertIn("مَصَارِيفُ", x["grammar"][0])
        self.assertIn("مَصْرُوفَاتٌ", x["grammar"][0])
        y = entry("entries_level4_draft_07_08.json", "l4draft07_033")
        self.assertIn(normalized("مُصْطَلَحٌ عَلَيْهَا"), y["examples_ar"][0])
        self.assertTrue(any(r["chapter"] == 13 for r in y["book_references"]))
