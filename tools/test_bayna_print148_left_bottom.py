import json
from pathlib import Path
import unittest

from unicodedata import normalize

def entries(name):
    file = Path("assets/data") / name
    return {entry["id"]: entry for entry in json.loads(file.read_text())["entries"]}


class BaynaPrint148LeftBottomTest(unittest.TestCase):
    def test_existing_taste_and_relative_ids_keep_textbook_positions(self):
        for file, id_, pos in (
            ("entries_bayna_textbook_v4u10_20261211.json", "bayna_textbook_v4u10_018", 18),
            ("entries_bayna_textbook_v2u01_20261209.json", "bayna_textbook_v2u01_029", 29),
        ):
            row = entries(file)[id_]
            self.assertEqual(row["book_reference"]["printed_glossary_position"], pos)
            self.assertEqual(row["source_provenance"]["printed_page"], 148)
            self.assertEqual(row["source_provenance"]["print_segment"], "left_bottom")
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))

    def test_possessive_plural_is_one_heading_and_relative_plural_is_distinct(self):
        rows = entries("entries_bayna_print148_left_bottom_20261213.json")
        possessive = rows["bayna_print148_20261213_015"]
        relative = rows["bayna_print148_20261213_017"]
        self.assertEqual(possessive["source_provenance"]["inflectional_forms"], ["ذَوُو", "ذَوِي"])
        self.assertEqual(relative["arabic"], normalize("NFC", "الَّذِينَ"))
        self.assertEqual(relative["source_provenance"]["printed_example_headword"], normalize("NFC", "الَّذِي"))
        self.assertIn(normalize("NFC", "وَمَا يُلَقَّاهَا إِلَّا الَّذِينَ صَبَرُوا."), relative["examples_ar"])
