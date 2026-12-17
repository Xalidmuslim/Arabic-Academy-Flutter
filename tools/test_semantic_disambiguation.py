"""Structural regression tests for newly written multi-sense Arabic explanatory cards."""
import json
from pathlib import Path
import unittest
from validate_dictionary import ROOT, load_corpus, ARABIC_LETTER, INVALID_SCRIPT

NAME = "assets/data/entries_semantic_disambiguation_20261025.json"

class SemanticDisambiguationTests(unittest.TestCase):
    def test_each_new_sense_is_distinct_and_supplied_with_context(self):
        part = json.loads((ROOT / NAME).read_text(encoding="utf-8"))
        self.assertEqual(part["source_status"], "original_lexicography_not_publisher_collated")
        records = part["entries"]
        self.assertGreaterEqual(len(records), 55)
        self.assertEqual(len({e["arabic"] for e in records}), len(records))
        for e in records:
            self.assertGreaterEqual(len(e["additional_meanings_ar"]), 1, e["arabic"])
            self.assertTrue(e["grammar"], e["arabic"])
            self.assertTrue(e["collocations"], e["arabic"])
            self.assertTrue(e["examples_ar"], e["arabic"])
            self.assertGreaterEqual(len(e["usage_note_ar"]), 25, e["arabic"])
            if e["id"] == "semantic_polysemy_20261025_002":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 14))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"]), (20, 160))
                self.assertIn("anatomical sense", ref["attribution_note"])
            elif e["id"] == "semantic_polysemy_20261025_030":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 15))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"]), (26, 190))
            elif e["id"] == "semantic_polysemy_20261025_018":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 1, 1))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"],
                                  ref["pdf_lesson_page"]), (13, 7, 35))
            elif e["id"] == "semantic_polysemy_20261025_037":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 2, 82))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (46, 228, 29, 57))
            elif e["id"] == "semantic_polysemy_20261025_026":
                ref, v4 = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 2, 93))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (58, 228, 24, 52))
                self.assertEqual(tuple(v4[k] for k in ("book", "part", "chapter", "source_type",
                                                       "printed_glossary_position", "pdf_glossary_page",
                                                       "printed_lesson_page", "pdf_lesson_page")),
                                 (4, 1, 3, "print_textbook_index_position", 63, 218, 47, 65))
            elif e["id"] == "semantic_polysemy_20261025_060":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 3, 71))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (30, 228, 55, 83))
            elif e["id"] == "semantic_polysemy_20261025_034":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 6, 93))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (53, 229, 125, 153))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/جول", e["sources"])
            elif e["id"] == "semantic_polysemy_20261025_027":
                ref, v4 = e["book_references"]
                self.assertEqual(tuple(v4[k] for k in ("book", "part", "chapter", "source_type",
                                                       "printed_glossary_position", "pdf_glossary_page",
                                                       "printed_lesson_page", "pdf_lesson_page")),
                                 (4, 2, 11, "print_textbook_index_position", 29, 218, 279, 63))
                self.assertEqual(v4["printed_headword"], "ظَهْر")
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                        "printed_glossary_position", "pdf_glossary_page",
                                                        "printed_lesson_page", "pdf_lesson_page")),
                                 (2, 2, 9, "print_textbook_index_position", 41, 228, 237, 31))
                self.assertIn("ظُهُورُ النَّجْمِ", e["usage_note_ar"])
            elif e["id"] == "semantic_polysemy_20261025_003":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 10))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (58, 228, 259, 53))
                self.assertEqual(ref["printed_headword"], "يَد")
            elif e["id"] == "semantic_polysemy_20261025_004":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 10))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (56, 228, 259, 53))
                self.assertEqual(ref["printed_headword"], "وَجْه")
            elif e["id"] == "semantic_polysemy_20261025_001":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 15))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (38, 229, 381, 175))
                self.assertEqual(ref["printed_headword"], "عُيُون")
                self.assertIn("مَنْبَعُ مَاءٍ", e["additional_meanings_ar"][0])
            elif e["id"] == "semantic_polysemy_20261025_061":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 3, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("سُلْطَةٌ", 24, 173, 200, 42, 68))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/سلط", e["sources"])
            elif e["id"] == "semantic_polysemy_20261025_025":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 5, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("نَظَرٌ", 39, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (88, 114))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=114",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نظر",
                    "https://almougem.com/search.php?mdatabase=lmougem&query=نظر",
                ])
            elif e["id"] == "semantic_polysemy_20261025_035":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (4, 1, 4, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("نُور", 49, 200, 218, 69, 87))
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=87",
                              e["sources"])
            elif e["id"] == "semantic_polysemy_20261025_065":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (4, 1, 5, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("رِئاسَةِ", 19, 201, 219, 101, 119))
            elif e["id"] == "semantic_polysemy_20261025_053":
                ref, = e["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                           "printed_headword", "printed_glossary_position",
                                           "printed_glossary_page", "pdf_glossary_page",
                                           "printed_lesson_page", "pdf_lesson_page")),
                    (4, 2, 9, "print_textbook_index_position", "حِساب", 20, 434, 218, 237, 21),
                )
            elif e["id"] == "semantic_polysemy_20261025_040":
                ref, = e["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                           "printed_headword", "printed_glossary_position",
                                           "printed_glossary_page", "pdf_glossary_page",
                                           "printed_lesson_page", "pdf_lesson_page")),
                    (4, 2, 12, "print_textbook_index_position", "وَرَقة", 58, 434, 218, 301, 85),
                )
                self.assertIn("A sheet of paper, not a leaf", ref["attribution_note"])
            else:
                self.assertFalse(e["book_references"], e["arabic"])
            for item in [e["meaning_ar"], e["usage_note_ar"], *e["additional_meanings_ar"]]:
                self.assertIsNotNone(ARABIC_LETTER.search(item))
                self.assertIsNone(INVALID_SCRIPT.search(item))
            self.assertNotEqual(e["meaning_ar"], e["additional_meanings_ar"][0])
    def test_chunk_registered_and_canonical_ids_unique(self):
        corpus = load_corpus()
        self.assertIn(NAME, corpus["files"])
        self.assertEqual(len({e["id"] for e in corpus["entries"]}), len(corpus["entries"]))
        self.assertEqual(len({e["arabic"] for e in corpus["entries"]}), len(corpus["entries"]))

if __name__ == "__main__":
    unittest.main()
