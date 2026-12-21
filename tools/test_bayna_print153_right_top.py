import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(filename, word_id):
    return next(e for e in json.loads((ROOT / filename).read_text())["entries"] if e["id"] == word_id)

class BaynaPrint153RightTopTest(unittest.TestCase):
    def test_return_preserves_one_excerpt_and_existing_id(self):
        word = entry("entries.json", "demo27")
        self.assertEqual(word["source_provenance"]["printed_page"], 153)
        self.assertEqual(word["source_provenance"]["quran_reference"], "7:150")
        self.assertTrue(word["examples_ar"][1].endswith("مِنْ بَعْدِي."))
        self.assertEqual(word["book_references"][0]["printed_glossary_page"], 200)

    def test_tremble_keeps_both_printed_sources_and_textbook_id(self):
        word = entry("entries_bayna_textbook_v4u11_20261211.json", "bayna_textbook_v4u11_020")
        self.assertEqual(word["source_provenance"]["printed_verbal_nouns"], ["رَجْفٌ", "رَجَفَانٌ"])
        self.assertEqual(word["examples_ar"][1], normalize("NFC", "يَوْمَ تَرْجُفُ الرَّاجِفَةُ."))
        self.assertEqual(word["book_reference"]["printed_glossary_page"], 434)

    def test_singular_has_its_own_page_and_two_distinct_citations(self):
        word = entry("entries_bayna_textbook_v1u14_20261209.json", "bayna_textbook_v1u14_022")
        pl = entry("entries_bayna_textbook_v2u01_20261209.json", "bayna_textbook_v2u01_031")
        self.assertEqual(word["source_provenance"]["quran_references"], ["2:282", "4:34"])
        self.assertEqual(word["source_provenance"]["printed_plural"], "رِجَالٌ")
        self.assertEqual(word["source_provenance"]["printed_page"], 153)
        self.assertEqual(pl["source_provenance"]["cross_reference"], word["arabic"])
        self.assertEqual(pl["source_provenance"]["printed_page"], 152)
        originals = [r for r in word["book_references"]
                     if r["source_type"] == "print_textbook_index_position"]
        self.assertEqual(
            [(r["book"], r["part"], r["chapter"], r["printed_glossary_position"],
              r["pdf_glossary_page"]) for r in originals],
            [(1, 2, 14, 22, 260), (2, 1, 3, 26, 228)],
        )
