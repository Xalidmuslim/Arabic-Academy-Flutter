import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage318RightTop(unittest.TestCase):
    def test_restored_heading_and_old_continuous_id(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print318_right_top_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مُسْتَهْتِرٌ"])
        self.assertEqual(rows[0]["examples_ar"][0], "لَا تَتَّبِعْ هَذَا الْمُسْتَهْتِرَ.")
        x = entry("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_018")
        self.assertEqual(x["source_provenance"]["printed_page"], 318)
        self.assertIn("مَا زَالَ الدَّرْسُ مُسْتَمِرًّا.", x["examples_ar"])

    def test_consumer_and_consumed_not_merged(self):
        for f, k in [("entries_daily_society_20261025.json", "editorial_daily_society_20261025_035"), ("entries_nouns_commerce_20261025.json", "ind_noun_commerce_20261026_078")]:
            x = entry(f, k)
            self.assertEqual(x["arabic"], "مُسْتَهْلِكٌ")
            self.assertEqual(x["source_provenance"]["contrasting_picture_caption"], "مُنْتِجٌ")
            self.assertIn("اِشْتَرَى الْمُسْتَهْلِكُونَ كُلَّ الْبِضَاعَةِ.", x["examples_ar"])
        x = entry("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_182")
        self.assertEqual(x["arabic"], "مُسْتَهْلَكٌ")
        self.assertFalse(x.get("source_provenance"))
