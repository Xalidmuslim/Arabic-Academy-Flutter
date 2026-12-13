import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
FILE="entries_bayna_print155_right_bottom_20261213.json"
def n(s):
    return normalize("NFC",s)

class BaynaPrint155RightBottomTest(unittest.TestCase):
    def test_plural_cross_reference_and_draw_verb(self):
        rows=json.loads((ROOT/FILE).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows],["رُسُلٌ","رَسَمَ"])
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"],"رَسُولٌ")
        self.assertIn("يَرْسُمُ",rows[1]["grammar"][0])
        self.assertEqual(rows[1]["examples_ar"][0],n("رَسَمَ دَائِرَةً حَوْلَ الْجَوَابِ الصَّحِيحِ."))
    def test_official_preserves_stable_id_and_cross_column_example(self):
        x=next(e for e in json.loads((ROOT/"entries_adjectives_cognition_20261025.json").read_text())["entries"] if e["id"]=="ind_adjective_cognition_20261025_031")
        self.assertEqual(x["source_provenance"]["print_continuation_column"],"left")
        self.assertEqual(x["book_references"][0]["index"],68)
        self.assertEqual(x["examples_ar"][0],n("لَا تَخْرُجْ فِي أَثْنَاءِ سَاعَاتِ الْعَمَلِ الرَّسْمِيِّ."))
        self.assertEqual(x["examples_ar"][1],n("أَحْضُرُ إِلَى الْعَمَلِ بِالزِّيِّ الرَّسْمِيِّ."))
