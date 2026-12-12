import json
from pathlib import Path
import unittest
import unicodedata

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class Printed84Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_excerpts_and_same_textbook_ids(self):
        rows = json.loads((D / "entries_bayna_print84_20261212.json").read_text())["entries"]
        noun, expose = rows[:2]
        self.assertEqual(N(noun["arabic"]), N("تَعْذِيبٌ"))
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("عَذَّبَ"))
        self.assertEqual(expose["examples_ar"][1], N("عِنْدَ إِشَارَةِ الْمُرُورِ تَعَرَّضَ لِحَادِثٍ أَلِيمٍ."))
        def row(file, entry_id):
            return next(r for r in json.loads((D / file).read_text())["entries"] if r["id"] == entry_id)
        identify_noun = row("entries_bayna_textbook_v4u13_20261212.json", "bayna_textbook_v4u13_016")
        identify = row("entries_bayna_textbook_v4u06_20261211.json", "bayna_textbook_v4u06_010")
        self.assertEqual(identify_noun["source_provenance"]["cross_reference"], N("تَعَرَّفَ"))
        self.assertEqual(identify["examples_ar"][1], N("تَعَرَّفْ إِلَى اللَّهِ فِي الرَّخَاءِ يَعْرِفْكَ فِي الشِّدَّةِ."))
        self.assertEqual(identify["source_provenance"]["hadith_examples_status"], "printed_excerpt_verified_against_al_nawawi_other_transmission")
        self.assertTrue(identify["book_references"])
