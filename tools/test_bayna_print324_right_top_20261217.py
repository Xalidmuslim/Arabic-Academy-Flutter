import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage324RightTop(unittest.TestCase):
    def assert_scan(self, x, printed_count):
        p = x["source_provenance"]
        self.assertEqual((p["printed_page"],p["pdf_page"],p["print_column"]), (324,327,"right"))
        self.assertTrue(all(y.startswith("printed_") for y in x["example_evidence"][:printed_count]))
        self.assertEqual(x["example_evidence"][printed_count:], ["editorial_example_i3rab_reviewed"])

    def test_rain_has_both_parallel_verse_references(self):
        for f,i in [("entries.json","l1u10_038"),("entries_level3_13_14.json","l3u14_009"),("entries_nouns_environment_20261025.json","ind_noun_environment_20261026_017")]:
            x = entry(f,i)
            self.assert_scan(x,3)
            self.assertEqual(x["source_provenance"]["quran_reference"], "26:173; 27:58")
            self.assertEqual(x["examples_ar"][2], "وَأَمْطَرْنَا عَلَيْهِمْ مَطَرًا فَسَاءَ مَطَرُ الْمُنْذَرِينَ")
            self.assertEqual(x["example_evidence"][2], "printed_quran_full_verse")
            self.assertIn("مَفْعُولٌ مُطْلَقٌ", x["usage_note_ar"])

    def test_hammer_and_restaurant_keep_existing_ids_and_examples(self):
        for f,i in [("entries_editorial_architecture_20261026.json","editorial_architecture_20261026_092"),("entries_practical_crafts_20261025.json","editorial_crafts_20261025_003")]:
            x = entry(f,i)
            self.assert_scan(x,1)
            self.assertEqual(x["examples_ar"][0], "اِسْتَعْمِلِ الْمِطْرَقَةَ لِإِصْلَاحِ هَذَا الْمَعْدِنِ.")
        x = entry("entries.json","l1u5_001")
        self.assert_scan(x,2)
        self.assertEqual(x["examples_ar"][1], unicodedata.normalize("NFC","هَذَا الْمَطْعَمُ مَشْهُورٌ بِطَعَامِهِ اللَّذِيذِ."))
