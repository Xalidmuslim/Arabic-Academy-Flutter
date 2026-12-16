import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage320LeftTail(unittest.TestCase):
    def test_exact_printed_quran_excerpts(self):
        name = "entries_bayna_print320_left_tail_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مِشْكَاةٌ", "مَشْكُورٌ", "مُشْمِسٌ"])
        self.assertEqual(rows[0]["examples_ar"], ["كَمِشْكَاةٍ فِيهَا مِصْبَاحٌ"])
        self.assertEqual(rows[1]["examples_ar"][1], "وَكَانَ سَعْيُكُمْ مَشْكُورًا")
        self.assertEqual(rows[2]["source_provenance"]["contrasting_picture_caption"], "غَائِمٌ")

    def test_scene_continuation_keeps_original_id_and_four_examples(self):
        x = entry("entries_bayna_textbook_v3u12_20261210.json", "bayna_textbook_v3u12_048")
        self.assertEqual(x["source_provenance"]["continued_on_printed_page"], 321)
        self.assertEqual(x["source_provenance"]["continued_on_pdf_page"], 324)
        self.assertEqual(x["book_references"][0]["chapter"], 12)
        self.assertEqual(x["example_evidence"][:4], ["printed_source_example"] * 4)
        self.assertEqual(x["examples_ar"][3], "هَذَا هُوَ الْمَشْهَدُ الْأَخِيرُ مِنَ الْمَسْرَحِيَّةِ.")
        for f,i in [("entries.json","l1u11_010"),("entries_level3_11_12.json","l3u12_026")]:
            x = entry(f,i)
            self.assertEqual(x["source_provenance"]["printed_page"], 320)
            self.assertEqual(x["examples_ar"][0], "وَاجَهَ مُشْكِلَاتٍ كَثِيرَةً فِي شَبَابِهِ.")
