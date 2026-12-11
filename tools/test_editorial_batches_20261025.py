"""Quality gate for original Arabic-Arabic editorial vocabulary batches."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = (
 "assets/data/entries_emotional_literacy_20261025.json",
 "assets/data/entries_rights_procedures_20261025.json",
)
AR = re.compile(r"[\u0621-\u064A]")
LATIN = re.compile(r"[A-Za-zА-Яа-яЁё]")

class EditorialBatchTests(unittest.TestCase):
    def test_two_new_chunks_are_in_manifest_and_form_complete_articles(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text(encoding="utf-8"))
        for filename in FILES:
            with self.subTest(filename=filename):
                self.assertIn(filename, manifest["files"])
                blob = json.loads((ROOT / filename).read_text(encoding="utf-8"))
                self.assertEqual(blob["source_status"], "original_editorial_not_book_collated")
                entries = blob["entries"]
                self.assertGreaterEqual(len(entries), 30)
                self.assertEqual(len({x["arabic"] for x in entries}), len(entries))
                for item in entries:
                    if item["id"] == "editorial_emotional_20261025_013":
                        ref, = item["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                        self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]), (32, 228, 285, 79))
                        self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/رهب", item["sources"])
                    elif item["id"] == "editorial_emotional_20261025_003":
                        ref, = item["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 6, "print_textbook_index_position"))
                        self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                         ("حَيْرَةٌ", 27, 174, 201))
                        self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (108, 134))
                        self.assertEqual(item["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=134",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حير",
                        ])
                    elif item["id"] == "editorial_emotional_20261025_001":
                        ref, theme12 = item["book_references"]
                        self.assertEqual((theme12["book"], theme12["part"], theme12["chapter"], theme12["source_type"]),
                                         (3, 2, 12, "print_textbook_index_position"))
                        self.assertEqual((theme12["printed_headword"], theme12["printed_glossary_position"],
                                          theme12["printed_lesson_page"], theme12["pdf_lesson_page"]),
                                         ("اِنْفِعَالٌ", 12, 267, 83))
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 7, "print_textbook_index_position"))
                        self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                         ("اِنْفِعَالٌ", 9, 174, 201))
                        self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (129, 155))
                        self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/فعل", item["sources"])
                    elif item["id"] == "editorial_procedures_20261025_009":
                        ref, = item["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                         (3, 2, 12, "print_textbook_index_position"))
                        self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         ("تَعْوِيضٌ", 19, 267, 83))
                        self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عوض", item["sources"])
                    elif item["id"] == "editorial_emotional_20261025_011":
                        ref, = item["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                         (4, 2, 14, "print_textbook_index_position"))
                        self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]), (21, 219, 355, 139))
                        self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/اطمأن", item["sources"])
                    else:
                        self.assertEqual(item["book_references"], [])
                    for key in ("meaning_ar", "usage_note_ar"):
                        self.assertGreaterEqual(len(item[key]), 18, item["arabic"])
                        self.assertTrue(AR.search(item[key]))
                        self.assertFalse(LATIN.search(item[key]))
                    for key in ("grammar", "collocations", "examples_ar"):
                        self.assertTrue(item[key], item["arabic"])
                    for key in ("additional_meanings_ar", "synonyms", "antonyms"):
                        self.assertIsInstance(item[key], list)
                    for field in ("grammar", "collocations", "examples_ar",
                                  "synonyms", "antonyms", "additional_meanings_ar"):
                        for value in item[field]:
                            self.assertFalse(LATIN.search(value), item["arabic"])

if __name__ == "__main__":
    unittest.main()
