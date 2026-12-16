import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage317LeftRest(unittest.TestCase):
    def test_existing_future_and_stable_links(self):
        for f, k in [("entries_level2_11_12.json", "l2u12_006"), ("entries_level3_13_14.json", "l3u13_026")]:
            x = entry(f, k)
            self.assertEqual(x["arabic"], "مُسْتَقْبَلٌ")
            self.assertEqual((x["source_provenance"]["printed_page"], x["source_provenance"]["pdf_page"]), (317,320))
            self.assertIn("لَا يَعْلَمُ مَا يَحْدُثُ فِي الْمُسْتَقْبَلِ إِلَّا اللَّهُ.", x["examples_ar"])
        stable = entry("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_073")
        self.assertEqual(stable["book_references"][0]["chapter"], 14)
        self.assertEqual(stable["source_provenance"]["contrasting_picture_caption"], "مُتَنَقِّلٌ")

    def test_straight_senses_and_exact_verse(self):
        x = entry("entries_adjectives_material_20261025.json", "ind_adjective_material_20261025_049")
        self.assertEqual(x["source_provenance"]["quran_reference"], "1:6")
        self.assertEqual(x["examples_ar"][1], "اهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ")
        self.assertEqual(x["example_evidence"][1], "printed_quran_full_verse")
        self.assertIn("كَانَ رَجُلًا مُسْتَقِيمَ الْخُلُقِ.", x["examples_ar"])
