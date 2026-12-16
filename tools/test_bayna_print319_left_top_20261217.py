import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage319LeftTop(unittest.TestCase):
    def test_existing_muslim_id_and_exact_quotation_limits(self):
        x = entry("entries_bayna_textbook_v2u02_20261209.json", "bayna_textbook_v2u02_051")
        self.assertEqual(x["source_provenance"]["printed_page"], 319)
        self.assertEqual(x["source_provenance"]["print_column"], "left")
        self.assertEqual(x["book_references"][0]["chapter"], 2)
        self.assertEqual(x["examples_ar"][1:3], ["الْمُسْلِمُ مَنْ سَلِمَ الْمُسْلِمُونَ مِنْ لِسَانِهِ وَيَدِهِ.", "وَأَنَا أَوَّلُ الْمُسْلِمِينَ"])
        self.assertEqual(x["source_provenance"]["quran_reference"], "6:163")

    def test_new_heads_and_limited_relations(self):
        name = "entries_bayna_print319_left_top_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مَسْكَنَةٌ", "مِسْكِينٌ", "مُسَلْسَلٌ"])
        self.assertEqual(rows[1]["source_provenance"]["contrasting_picture_caption"], "غَنِيٌّ")
        self.assertEqual(rows[1]["examples_ar"][1], "وَآتِ ذَا الْقُرْبَى حَقَّهُ وَالْمِسْكِينَ")
        self.assertEqual(rows[0]["examples_ar"][1], "وَضُرِبَتْ عَلَيْهِمُ الذِّلَّةُ وَالْمَسْكَنَةُ")
