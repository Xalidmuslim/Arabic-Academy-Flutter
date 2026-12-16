import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
P = "entries_bayna_print314_right_20261216.json"

def entries(file):
    return json.loads((DATA / file).read_text())["entries"]

def entry(file, id):
    return next(x for x in entries(file) if x["id"] == id)

class RightColumn314Test(unittest.TestCase):
    def test_exact_printed_heads_and_preserved_facilities_id(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{P}", manifest["files"])
        self.assertEqual([x["arabic"] for x in entries(P)], ["مَرْضَى", "مَرْفَأٌ", "مَرَقَ"])
        elbow = entry("entries_level4_draft_15_16.json", "l4u15_005")
        src = elbow["source_provenance"]
        self.assertEqual(elbow["arabic"], "مِرْفَقٌ")
        self.assertEqual(src["old_editorial_headword"], "مَرْفَقٌ")
        self.assertEqual((src["printed_page"], src["pdf_page"], src["quran_reference"]), (314, 317, "5:6"))
        self.assertEqual((elbow["book_reference"]["book"], elbow["book_reference"]["chapter"]), (4, 15))
        self.assertIn("فَاغْسِلُوا وُجُوهَكُمْ وَأَيْدِيَكُمْ إِلَى الْمَرَافِقِ", elbow["examples_ar"])
        self.assertIn("مَرْفِقٌ", " ".join(elbow["grammar"]))

    def test_distinct_broth_and_attested_pasture_grazing_sense(self):
        broth = entry("entries_daily_food_20261025.json", "editorial_daily_food_20261025_044")
        pasture = entry("entries_level3_09_10.json", "l3u10_018")
        self.assertEqual(broth["source_provenance"]["print_example_continuation"]["column"], "left")
        self.assertIn("printed_hadith_lexicon_variant", broth["example_evidence"])
        self.assertIn("وَالَّذِي أَخْرَجَ الْمَرْعَى", pasture["examples_ar"])
        self.assertEqual(pasture["source_provenance"]["quran_reference"], "87:4")
        self.assertEqual([x["chapter"] for x in pasture["book_references"]], [10, 11])
