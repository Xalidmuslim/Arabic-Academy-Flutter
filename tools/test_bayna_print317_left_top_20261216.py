import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage317LeftTop(unittest.TestCase):
    def test_receiving_is_distinct_from_future(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print317_left_top_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مُسْتَغْرِبٌ", "مُسْتَقْبِلٌ"])
        self.assertIn("أَنَا مُسْتَغْرِبٌ مِمَّا سَمِعْتُ.", rows[0]["examples_ar"])
        self.assertEqual(rows[1]["source_provenance"]["contrasting_picture_caption"], "مُوَدِّعٌ")
        self.assertEqual(entry("entries_level2_11_12.json", "l2u12_006")["arabic"], "مُسْتَقْبَلٌ")

    def test_readiness_and_secondhand_examples(self):
        ready = entry("entries_bayna_textbook_v4u09_20261211.json", "bayna_textbook_v4u09_051")
        self.assertEqual(ready["source_provenance"]["printed_page"], 317)
        self.assertIn("أَحْمَدُ مُسْتَعِدٌّ لِلسَّفَرِ غَدًا.", ready["examples_ar"])
        self.assertEqual(ready["book_references"][0]["chapter"], 9)
        used = entry("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_119")
        self.assertEqual(used["source_provenance"]["contrasting_picture_caption"], "جَدِيدٌ")
        self.assertIn("أُرِيدُ شِرَاءَ سَيَّارَةٍ مُسْتَعْمَلَةٍ لَا جَدِيدَةٍ.", used["examples_ar"])
