import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data")


def rows(file):
    return {e["id"]: e for e in json.loads((D / file).read_text())["entries"]}


class BaynaPrint152RightMiddleTest(unittest.TestCase):
    def test_building_and_fraction_do_not_share_a_headword(self):
        new = rows("entries_bayna_print152_right_middle_20261213.json")
        place = new["bayna_print152_20261213_004"]
        fraction = new["bayna_print152_20261213_005"]
        self.assertEqual(place["arabic"], "رَبْعٌ")
        self.assertEqual(fraction["arabic"], "رُبْعٌ")
        self.assertEqual(place["source_provenance"]["printed_plural"], "رُبُوعٌ")
        self.assertEqual(fraction["source_provenance"]["printed_plural"], "أَرْبَاعٌ")
        self.assertEqual(fraction["source_provenance"]["quran_word_form"], normalize("NFC", "الرُّبُعُ"))
        self.assertTrue(fraction["examples_ar"][0].endswith(normalize("NFC", "فَلَكُمُ الرُّبُعُ.")))

    def test_existing_particle_preserves_distinct_printed_and_quran_forms(self):
        particle = rows("entries_bayna_textbook_v2u10_20261210.json")["bayna_textbook_v2u10_029"]
        self.assertEqual(particle["book_reference"]["printed_glossary_position"], 29)
        self.assertEqual(particle["source_provenance"]["quran_word_form"], "رُبَمَا")
        self.assertEqual(particle["source_provenance"]["printed_spelling"], normalize("NFC", "رُبَّمَا"))
        self.assertTrue(particle["examples_ar"][1].startswith("رُبَمَا"))

    def test_group_pages_match_manually_verified_metadata(self):
        for file in D.glob("entries_bayna_print15[12]*.json"):
            for row in rows(file.name).values():
                page = row["source_provenance"]["printed_page"]
                self.assertIn(f"_page{page}_", row["source_group"], row["id"])
