import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
FILE="entries_bayna_print154_left_middle_20261213.json"
def n(s):
    return normalize("NFC", s)

class BaynaPrint154LeftMiddleTest(unittest.TestCase):
    def test_plural_cross_reference_and_sample_endings(self):
        rows=json.loads((ROOT/FILE).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["رَذَائِلُ","رَذِيلَةٌ"])
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"], "رَذِيلَةٌ")
        self.assertIn("رَذَائِلَ كَثِيرَةٍ",rows[0]["examples_ar"][0])
        self.assertIn("فَضِيلَةٌ",rows[1]["antonyms"])

    def test_drizzle_retains_existing_id_and_distinguishes_the_device(self):
        rows=json.loads((ROOT/"entries_nouns_environment_20261025.json").read_text())["entries"]
        x=next(e for e in rows if e["id"]=="ind_noun_environment_20261026_018")
        self.assertEqual(x["source_provenance"]["pdf_page"], 158)
        self.assertEqual(x["examples_ar"][0],n("بِالْخَارِجِ رَذَاذٌ، لَا تَحْتَاجُ مَعَهُ إِلَى مِظَلَّةٍ."))
        self.assertIn(n("الرَّذَّاذَةُ"),x["usage_note_ar"])
        self.assertIn("رَذَاذَةٌ",x["grammar"][0])
