import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage316LeftRest(unittest.TestCase):
    def test_exact_headwords_and_cross_references(self):
        name = "entries_bayna_print316_left_rest_20261216.json"
        files = json.loads((DATA / "corpus_manifest.json").read_text())["files"]
        self.assertIn(f"assets/data/{name}", files)
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مَسَاطِرُ", "مُسَاعِدٌ", "مَسَاكِنُ", "مَسَاكِينُ", "مَسَامِيرُ"])
        self.assertEqual([x["source_provenance"].get("cross_reference") for x in rows], ["مِسْطَرَةٌ", None, "مَسْكَنٌ", "مِسْكِينٌ", "مِسْمَارٌ"])
        self.assertEqual(rows[1]["examples_ar"][0], "عَرَضْنَا الْمُشْكِلَةَ عَلَى مُسَاعِدِ الْوَزِيرِ.")

    def test_example_differences_and_old_ids(self):
        travel = entry("entries.json", "l1u13_009")
        src = travel["source_provenance"]
        self.assertEqual((src["printed_page"], src["pdf_page"], src["contrasting_picture_caption"]), (316, 319, "مُقِيمٌ"))
        self.assertEqual(travel["examples_ar"][0], "أَنَا مُسَافِرٌ إِلَى بَلَدِي.")
        self.assertTrue(any(x["chapter"] == 13 for x in travel["book_references"]))
        equality = entry("entries_level3_03_04.json", "l3u03_015")
        self.assertIn("يَجِبُ عَلَى الْقَاضِي الْمُسَاوَاةُ بَيْنَ الْمُتَخَاصِمَيْنِ.", equality["examples_ar"])
        self.assertIn("لَا تَعْنِي", equality["usage_note_ar"])
