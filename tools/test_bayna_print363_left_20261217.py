import json
from pathlib import Path
import unicodedata
import unittest

DATA = Path(__file__).resolve().parents[1] / "assets/data"

def rows(name):
    return json.loads((DATA / name).read_text())["entries"]

def n(s):
    return unicodedata.normalize("NFC", s)

def one(file, identity):
    return next(x for x in rows(file) if x["id"] == identity)

class Print363Left(unittest.TestCase):
    def test_heads_and_printed_disagreement(self):
        cards = rows("entries_bayna_print363_left_20261217.json")
        self.assertEqual([x["arabic"] for x in cards], list(map(n, [
            "نَهَبَ", "نَهْدٌ", "نَهَرَ", "نَهَقَ", "نَهِلَ", "نَهْلٌ", "نَهِمٌ"
        ])))
        drinking = cards[4]
        self.assertEqual(drinking["source_provenance"]["printed_headword"], n("نَهَلَ"))
        self.assertEqual(drinking["visual_verification"]["status"], "printed_vocalization_conflict_requires_review")
        self.assertEqual(cards[5]["source_provenance"]["cross_reference"], n("نَهِلَ"))
        self.assertEqual(cards[2]["example_evidence"][0], "printed_quran_full_verse")
    def test_stable_river_and_rising_entries(self):
        river = one("entries_level3_13_14.json", "l3u14_006")
        related = one("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_051")
        self.assertTrue(river["book_references"])
        self.assertEqual(river["source_provenance"]["quran_references"], ["18:33", "71:12"])
        self.assertEqual(related["example_evidence"][2], "printed_quran_excerpt")
        self.assertTrue(related["examples_ar"][2].endswith(n("أَنْهَارًا")))
        rising = one("entries_verbs_home_20261025.json", "editorial_verbs_home_20261025_002")
        self.assertIn(n("نَهَضَتِ الْبِلَادُ فِي الْعَقْدِ الْأَخِيرِ."), rising["examples_ar"])
