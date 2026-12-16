import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage319RightRest(unittest.TestCase):
    def test_new_heads_and_primary_witnesses(self):
        name = "entries_bayna_print319_right_rest_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مَسْغَبَةٌ", "مَسَكَ", "مِسْكٌ", "مُسْكِتٌ"])
        self.assertEqual(rows[0]["examples_ar"], ["أَوْ إِطْعَامٌ فِي يَوْمٍ ذِي مَسْغَبَةٍ"])
        self.assertEqual(rows[1]["source_provenance"]["contrasting_picture_caption"], "أَطْلَقَ")
        self.assertEqual(rows[2]["examples_ar"], ["أَطْيَبُ الطِّيبِ الْمِسْكُ.", "خِتَامُهُ مِسْكٌ"])
        self.assertIn("١١٥٩٠", rows[2]["source_provenance"]["hadith_witness_reference"])

    def test_textbook_ids_and_text_crossing_columns(self):
        x = entry("entries_bayna_textbook_v4u04_20261211.json", "bayna_textbook_v4u04_042")
        self.assertEqual(x["source_provenance"]["printed_page"], 319)
        self.assertEqual(x["book_references"][0]["chapter"], 4)
        self.assertIn("هَلْ زُرْتَ مَدِينَةَ مَسْقَطَ؟", x["examples_ar"])
        x = entry("entries_bayna_textbook_v2u10_20261210.json", "bayna_textbook_v2u10_046")
        self.assertEqual(x["book_references"][0]["chapter"], 10)
        self.assertTrue(x["source_provenance"]["continues_in_left_column"])
        self.assertEqual(x["examples_ar"][2], "فَتِلْكَ مَسَاكِنُهُمْ لَمْ تُسْكَنْ مِنْ بَعْدِهِمْ")
