import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage319RightTop(unittest.TestCase):
    def test_exact_printed_quran_boundaries(self):
        new = "entries_bayna_print319_right_top_20261216.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{new}" in m["files"])
        a = entry(new, "bayna_print319_right_top_20261217_1281")
        self.assertEqual(a["arabic"], "مُسْرِفٌ")
        self.assertEqual(a["examples_ar"][1], "وَلَا تُسْرِفُوا إِنَّهُ لَا يُحِبُّ الْمُسْرِفِينَ")
        self.assertEqual(a["source_provenance"]["contrasting_picture_caption"], "مُقْتَصِدٌ")
        self.assertEqual(a["source_provenance"]["quran_reference"], "7:31")
        b = entry("entries_bayna_textbook_v2u15_20261210.json", "bayna_textbook_v2u15_046")
        self.assertEqual(b["source_provenance"]["quran_reference"], "84:13")
        self.assertEqual(b["examples_ar"][1], "إِنَّهُ كَانَ فِي أَهْلِهِ مَسْرُورًا")
        self.assertEqual(b["source_provenance"]["contrasting_picture_caption"], "حَزِينٌ")
        self.assertEqual(b["book_references"][0]["chapter"], 15)

    def test_existing_stage_and_ruler_cards(self):
        for f, i, example in [
            ("entries_nouns_arts_media_20261026.json", "editorial_arts_20261026_114", "عُرِضَتْ عَلَى الْمَسْرَحِ مَسْرَحِيَّةُ الْبُخَلَاءِ."),
            ("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_010", "اِسْتَخْدِمِ الْمِسْطَرَةَ لِيَسْتَقِيمَ الْخَطُّ."),
        ]:
            x = entry(f, i)
            self.assertEqual(x["source_provenance"]["printed_page"], 319)
            self.assertEqual(x["source_provenance"]["pdf_page"], 322)
            self.assertEqual(x["examples_ar"][0], example)
            self.assertEqual(x["example_evidence"][0], "printed_source_example")
