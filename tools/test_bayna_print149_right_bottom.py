import json
from pathlib import Path
import unittest
from unicodedata import normalize


def get(file, wanted):
    p = Path("assets/data") / file
    return next(row for row in json.loads(p.read_text())["entries"] if row["id"] == wanted)


class BaynaPrint149RightBottomTest(unittest.TestCase):
    def test_head_and_heads_of_institutions_remain_separate(self):
        head = get("entries_semantic_disambiguation_20261025.json", "semantic_polysemy_20261025_002")
        leaders = get("entries_bayna_textbook_v4u05_20261211.json", "bayna_textbook_v4u05_020")
        self.assertIn("رُؤُوسٌ", head["grammar"][0])
        self.assertEqual(leaders["arabic"], "رُؤَسَاءُ")
        self.assertEqual(head["source_provenance"]["quran_reference"], "7:150")
        self.assertEqual(leaders["source_provenance"]["cross_reference"], "رَئِيسٌ")
        self.assertEqual(leaders["book_reference"]["printed_glossary_position"], 20)

    def test_capitalist_has_original_kasra_and_separate_textbook_reference(self):
        row = get("entries_bayna_textbook_v4u09_20261211.json", "bayna_textbook_v4u09_023")
        self.assertEqual(normalize("NFC", row["arabic"]), normalize("NFC", "رَأْسِمَالِيٌّ"))
        self.assertEqual(row["book_reference"]["printed_glossary_position"], 23)
        self.assertEqual(row["source_provenance"]["print_segment"], "right_bottom")
        self.assertEqual(row["source_provenance"]["printed_page"], 149)

    def test_new_examples_keep_original_and_editorial_evidence_separate(self):
        f = "entries_bayna_print149_right_bottom_20261213.json"
        for i in (7, 8):
            row = get(f, f"bayna_print149_20261213_{i:03d}")
            self.assertEqual(row["example_evidence"], [
                "printed_source_example", "editorial_example_i3rab_reviewed",
            ])
        self.assertEqual(get(f, "bayna_print149_20261213_008")["source_provenance"]["quran_reference"], "24:2")
