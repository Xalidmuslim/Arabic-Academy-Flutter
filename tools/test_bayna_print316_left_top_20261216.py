import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage316LeftTop(unittest.TestCase):
    def test_plural_links_without_merging_singular_and_plural(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print316_left_top_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([(x["arabic"], x["source_provenance"]["cross_reference"]) for x in rows], [("مَسَائِلُ", "مَسْأَلَةٌ")])
        mosques = entry("entries_bayna_textbook_v2u04_20261210.json", "bayna_textbook_v2u04_046")
        self.assertEqual((mosques["source_provenance"]["print_segment"], mosques["source_provenance"]["cross_reference"]), ("top", "مَسْجِدٌ"))
        self.assertEqual(mosques["book_references"][0]["chapter"], 4)

    def test_examples_keep_original_ids_and_source(self):
        duty = entry("entries.json", "l2u03_018")
        self.assertEqual(duty["source_provenance"]["printed_page"], 316)
        self.assertIn("مِنْ مَسْؤُولِيَّاتِ الرَّاعِي إِصْلَاحُ أَمْرِ رَعِيَّتِهِ.", duty["examples_ar"])
        area = entry("entries_level2_13_14.json", "l2u13_005")
        self.assertEqual(area["arabic"], "مِسَاحَةٌ")
        self.assertIn("مِسَاحَةُ بَيْتِي أَلْفُ مِتْرٍ مُرَبَّعٍ.", area["examples_ar"])
        self.assertIn("شَارَكْتُ فِي مُسَابَقَةٍ.", entry("entries_level2_07_08.json", "l2u08_004")["examples_ar"])
