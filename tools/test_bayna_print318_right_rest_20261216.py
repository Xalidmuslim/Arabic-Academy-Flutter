import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage318RightRest(unittest.TestCase):
    def test_restored_forms_kept_separate(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print318_right_rest_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مَسْتُورٌ", "مُسْتَوْرَدٌ"])
        self.assertEqual(rows[0]["source_provenance"]["contrasting_picture_caption"], "مَكْشُوفٌ")
        self.assertIn("هَذَا التِّلْفَازُ مُسْتَوْرَدٌ مِنَ الْيَابَانِ.", rows[1]["examples_ar"])

    def test_existing_level_ids_and_open_ending(self):
        for f, k in [("entries_level3_05_06.json", "l3u05_023"), ("entries_daily_education_20261025.json", "editorial_daily_education_20261025_061")]:
            x = entry(f, k)
            self.assertEqual(x["source_provenance"]["printed_page"], 318)
            self.assertIn("عَنْ ذِي قَبْل", x["source_provenance"]["unresolved_printed_example"])
            self.assertFalse(any("ذِي قَبْل" in example for example in x["examples_ar"]))
            self.assertIn("اِرْتَفَعَ مُسْتَوَى مَاءِ النَّهْرِ اللَّيْلَةَ.", x["examples_ar"])
        storage = entry("entries_bayna_textbook_v4u07_20261211.json", "bayna_textbook_v4u07_025")
        self.assertEqual(storage["book_references"][0]["chapter"], 7)
        self.assertEqual(storage["source_provenance"]["pdf_page"], 321)
