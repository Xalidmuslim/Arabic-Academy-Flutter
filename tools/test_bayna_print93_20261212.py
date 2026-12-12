import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed93Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_boundary_and_textbook_link(self):
        f = "entries_bayna_print93_20261212.json"
        search, disguise_noun, deter = [get(f, f"bayna_print93_20261212_{i:03d}") for i in (1, 2, 4)]
        disguise = get("entries_bayna_textbook_v4u09_20261211.json", "bayna_textbook_v4u09_018")
        for r in [search, disguise_noun, disguise, deter]:
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (93, 97))
        for r, verb in zip([search, disguise_noun, deter], ["نَقَّرَ", "تَنَكَّرَ", "نَكَّلَ"]):
            self.assertEqual(r["source_provenance"]["cross_reference"], N(verb))
            self.assertNotIn("printed_source_example", r["example_evidence"])
        self.assertEqual(disguise["example_evidence"][:2], ["printed_source_example"] * 2)
        self.assertEqual(disguise["book_references"][0]["printed_glossary_position"], 18)
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])
