"""Check the large independent Arabic-only daily life vocabulary batch."""
import json
import re
import unittest

from validate_dictionary import ROOT, load_corpus

CHUNKS = [
    "assets/data/entries_daily_education_20261025.json",
    "assets/data/entries_daily_travel_20261025.json",
    "assets/data/entries_daily_food_20261025.json",
    "assets/data/entries_daily_society_20261025.json",
]


class ExpandedDailyLexiconTests(unittest.TestCase):
    def test_large_batch_content_and_merge(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text(encoding="utf-8"))
        for chunk in CHUNKS:
            self.assertIn(chunk, manifest["files"])
        all_entries = []
        for chunk in CHUNKS:
            doc = json.loads((ROOT / chunk).read_text(encoding="utf-8"))
            self.assertEqual(doc["schema_version"], 3)
            self.assertEqual(doc["source_status"], "original_editorial_not_textbook_collated")
            self.assertGreaterEqual(len(doc["entries"]), 40)
            all_entries += doc["entries"]
        self.assertGreaterEqual(len(all_entries), 225)
        words = [entry["arabic"] for entry in all_entries]
        self.assertEqual(len(words), len(set(words)), "Duplicate fully-vocalized lemma in the large batch")
        self.assertEqual(len({entry["id"] for entry in all_entries}), len(all_entries))
        for entry in all_entries:
            lemma = entry["arabic"]
            self.assertRegex(lemma, r"[\u064b-\u0652]")
            self.assertGreaterEqual(len(entry["meaning_ar"]), 28, lemma)
            self.assertGreaterEqual(len(entry["usage_note_ar"]), 20, lemma)
            self.assertTrue(entry["grammar"], lemma)
            self.assertTrue(entry["examples_ar"], lemma)
            self.assertTrue(entry["collocations"], lemma)
            for key in ("grammar", "examples_ar", "collocations", "additional_meanings_ar", "synonyms", "antonyms"):
                self.assertIsInstance(entry[key], list)
            text_fields = [lemma, entry["meaning_ar"], entry["usage_note_ar"]]
            for key in ("grammar", "examples_ar", "collocations", "additional_meanings_ar"):
                text_fields.extend(entry[key])
            self.assertIsNone(re.search(r"[A-Za-zА-Яа-яЁё]", " ".join(text_fields)), lemma)
            if entry["id"] in {"editorial_daily_food_20261025_005", "editorial_daily_food_20261025_006", "editorial_daily_food_20261025_052"}:
                refs = entry["book_references"]
                self.assertEqual(len(refs), 1)
                self.assertEqual(
                    [(r["source_type"], r["book"], r["part"], r["chapter"],
                      r["printed_glossary_position"], r["printed_glossary_page"])
                     for r in refs],
                    [("print_textbook_index_position", 3, 2, 14,
                      {"editorial_daily_food_20261025_005": 69,
                       "editorial_daily_food_20261025_006": 41,
                       "editorial_daily_food_20261025_052": 34}[entry["id"]], 385)],
                )
            elif entry["id"] == "editorial_daily_travel_20261025_062":
                refs = entry["book_references"]
                self.assertEqual(
                    [(r["source_type"], r["book"], r["part"], r["chapter"],
                      r["printed_glossary_position"], r["printed_glossary_page"],
                      r["printed_lesson_page"]) for r in refs],
                    [("print_textbook_index_position", 3, 2, 16, 15, 385, 353)],
                )
            elif entry["id"] == "editorial_daily_food_20261025_033":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "index",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page")),
                    (3, 2, 16, 66, 37, 201, 169),
                )
            elif entry["id"] == "editorial_daily_society_20261025_009":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "index",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page", "printed_headword")),
                    (1, 1, 5, 58, 47, 258, 134, "مُضِيفَةٌ"),
                )
            elif entry["id"] == "editorial_daily_food_20261025_061":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 15))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"]), (17, 188))
                self.assertIn("الدَّوَاءِ", " ".join(entry["additional_meanings_ar"]))
            elif entry["id"] == "editorial_daily_society_20261025_056":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 15))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"]), (39, 190))
                self.assertEqual(ref["printed_headword"], "طَلَبٌ")
            elif entry["id"] == "editorial_daily_food_20261025_069":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 1, 1))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"]), (64, 228))
                self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (7, 35))
            elif entry["id"] == "editorial_daily_education_20261025_067":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 5, 50))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"]), (8, 229))
                self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (98, 126))
            elif entry["id"] == "editorial_daily_society_20261025_020":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 6, 96))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (56, 229, 120, 148))
            elif entry["id"] == "editorial_daily_travel_20261025_026":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 8, 47))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (13, 229, 177, 205))
            elif entry["id"] in {"editorial_daily_travel_20261025_025", "editorial_daily_education_20261025_005"}:
                ref, = entry["book_references"]
                expected_position = 63 if entry["id"].endswith("_025") else 64
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"],
                                  ref["printed_glossary_position"], ref["pdf_glossary_page"]),
                                 (2, 2, 9, "print_textbook_index_position", expected_position, 228))
                if expected_position == 63:
                    self.assertNotIn("pdf_lesson_page", ref)
                else:
                    self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (241, 35))
            elif entry["id"] == "editorial_daily_society_20261025_055":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 12))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_glossary_page"],
                                  ref["pdf_glossary_page"], ref["printed_lesson_page"],
                                  ref["pdf_lesson_page"]), (46, 434, 228, 302, 96))
            elif entry["id"] == "editorial_daily_food_20261025_066":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 14))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("غِذاء", 42, 435, 229, 363, 157))
            elif entry["id"] in {"editorial_daily_society_20261025_042", "editorial_daily_food_20261025_020", "editorial_daily_food_20261025_019", "editorial_daily_society_20261025_050"}:
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 16, "print_textbook_index_position"))
                pos, pdf = {"042": (10, 201), "020": (18, 206), "019": (21, 205), "050": (41, 192)}[entry["id"][-3:]]
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (pos, 229, pdf + 206, pdf))
            elif entry["id"] == "editorial_daily_society_20261025_041":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 16, "print_textbook_index_position"))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"], ref["pdf_lesson_page"]), (55, 403, 197))
            elif entry["id"] == "editorial_daily_education_20261025_011":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 2, "print_textbook_index_position"))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"], ref["pdf_lesson_page"]), (15, 23, 49))
            elif entry["id"] == "editorial_daily_education_20261025_036":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 4, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("تَدْوِينٌ", 15, 173, 200, 62, 88))
            elif entry["id"] == "editorial_daily_food_20261025_053":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 4, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("حَلَاوَةٌ", 19, 173, 200, 63, 89))
            elif entry["id"] == "editorial_daily_food_20261025_024":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 5, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("تَقْلِيبٌ", 12, 174, 201, 88, 114))
            elif entry["id"] == "editorial_daily_society_20261025_064":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                        "printed_glossary_position", "pdf_glossary_page",
                                                        "printed_lesson_page", "pdf_lesson_page")),
                                 (3, 2, 12, "print_textbook_index_position", 2, 200, 267, 83))
            elif entry["id"] == "editorial_daily_society_20261025_025":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                    "printed_headword", "printed_glossary_position", "pdf_glossary_page", "pdf_lesson_page")),
                    (4, 1, 8, "print_textbook_index_position", "إدارة", 3, 219, 187))
            elif entry["id"] == "editorial_daily_food_20261025_059":
                ref, = entry["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                           "printed_headword", "printed_glossary_position",
                                           "printed_glossary_page", "pdf_glossary_page",
                                           "printed_lesson_page", "pdf_lesson_page")),
                    (4, 2, 9, "print_textbook_index_position", "تخَزينِ", 13, 434, 218, 237, 21),
                )
            elif entry["id"] == "editorial_daily_education_20261025_010":
                ref, = entry["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page", "printed_headword")),
                    (4, 2, 9, "print_textbook_index_position", 45, 218, 21, "مُتَقَدِّم"),
                )
            elif entry["id"] == "editorial_daily_society_20261025_035":
                ref, = entry["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page", "printed_headword")),
                    (4, 2, 9, "print_textbook_index_position", 52, 218, 21, "مُسْتَهْلِك"),
                )
            elif entry["id"] == "editorial_daily_travel_20261025_020":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"]), (4, 2, 16, 16))
                self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (435, 219, 399, 183))
            else:
                self.assertEqual(entry["book_references"], [], lemma)
            if entry["id"] == "editorial_daily_food_20261025_005":
                self.assertTrue(lemma.startswith("مُ"))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/كون", entry["sources"])
            elif entry["id"] == "editorial_daily_food_20261025_052":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمض", entry["sources"])
            elif entry["id"] == "editorial_daily_education_20261025_040":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ملو", entry["sources"])
                self.assertEqual(entry["source_provenance"]["cross_reference"], "أَمْلَى")
            elif entry["id"] == "editorial_daily_society_20261025_051":
                self.assertEqual(entry["source_provenance"]["evidence_scope"], "printed_nested_nominal_subentry")
                self.assertEqual(entry["source_provenance"]["parent_printed_headword"], "أَوْصَلَ")
                self.assertTrue(entry["sources"])
            elif entry["id"] == "editorial_daily_travel_20261025_031":
                self.assertEqual(entry["source_provenance"]["printed_page"], 39)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وجه", "https://www.arabdict.com/ar/عربي-عربي/اتجاه"])
            elif entry["id"] == "editorial_daily_society_20261025_064":
                self.assertEqual(entry["source_provenance"]["printed_page"], 40)
                self.assertEqual(entry["source_provenance"]["cross_reference"], "اتَّفَقَ")
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وفق",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=83",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_075":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/احترم", entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 41)
            elif entry["id"] == "editorial_daily_society_20261025_013":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/احتفل", entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 41)
            elif entry["id"] == "editorial_daily_education_20261025_030":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثني"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 44)
            elif entry["id"] == "editorial_daily_education_20261025_065":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدد"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 46)
            elif entry["id"] == "editorial_daily_travel_20261025_047":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبل"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 47)
            elif entry["id"] == "editorial_daily_education_20261025_045":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/وعب", entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 49)
            elif entry["id"] == "editorial_daily_education_20261025_067":
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لحق",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سحب",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=126",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=127",
                ])
                self.assertEqual(entry["source_provenance"]["printed_page"], 55)
            elif entry["id"] == "editorial_daily_education_20261025_048":
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبه",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/غفل",
                ])
                self.assertEqual(entry["source_provenance"]["printed_page"], 57)
            elif entry["id"] == "editorial_daily_education_20261025_014":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/محن"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 56)
            elif entry["id"] == "editorial_daily_travel_20261025_062":
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نظر",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رقب",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=169",
                ])
                self.assertEqual(entry["source_provenance"]["printed_page"], 58)
            elif entry["id"] == "editorial_daily_food_20261025_033":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=169",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/الشَّوْكَةُ?exact_search=true",
                    "https://lisan.digital/ar/kok/شوك/sozluk/lisan",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/معنى-شيك",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_009":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=258",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=134",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/المضيف",
                ])
            elif entry["id"] == "editorial_daily_food_20261025_061":
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/نول", entry["sources"])
            elif entry["id"] == "editorial_daily_society_20261025_056":
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/طلب", entry["sources"])
            elif entry["id"] == "editorial_daily_food_20261025_069":
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=35", entry["sources"])
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشا", entry["sources"])
            elif entry["id"] == "editorial_daily_society_20261025_020":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/سعد", entry["sources"])
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=163", entry["sources"])
            elif entry["id"] == "editorial_daily_travel_20261025_026":
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=205", entry["sources"])
                self.assertIn("https://up.4read.net/zahef/books/1653671647.pdf#page=145", entry["sources"])
            elif entry["id"] in {"editorial_daily_travel_20261025_025", "editorial_daily_education_20261025_005"}:
                self.assertIn(ref["source_url"], entry["sources"])
                root = "نفذ" if entry["id"].endswith("_025") else "ندو"
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root, entry["sources"])
            elif entry["id"] == "editorial_daily_society_20261025_055":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=228",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=96",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عمل",
                ])
            elif entry["id"] == "editorial_daily_food_20261025_066":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=157",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/غذو",
                ])
            elif entry["id"] in {"editorial_daily_society_20261025_042", "editorial_daily_food_20261025_020", "editorial_daily_food_20261025_019", "editorial_daily_society_20261025_050"}:
                self.assertIn(ref["source_url"], entry["sources"])
                root = {"042": "سعر", "020": "برد", "019": "سخن"}.get(entry["id"][-3:])
                source = ("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root
                          if root else "https://sina.birzeit.edu/qabas/lemma/2021568200")
                self.assertIn(source, entry["sources"])
            elif entry["id"] == "editorial_daily_society_20261025_041":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + 'نتج', entry["sources"])
            elif entry["id"] == "editorial_daily_education_20261025_011":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرن", entry["sources"])
            elif entry["id"] == "editorial_daily_education_20261025_036":
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/دون", entry["sources"])
            elif entry["id"] == "editorial_daily_food_20261025_053":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=89",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حلو",
                ])
            elif entry["id"] == "editorial_daily_food_20261025_024":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=114",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قلب",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/تَقَلَّبَ?exact_search=true",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_025":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=187",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دور",
                ])
            elif entry["id"] == "editorial_daily_food_20261025_059":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=21",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خزن",
                    "https://forzagreen.github.io/arabterm/at_information_tech/",
                ])
            elif entry["id"] == "editorial_daily_education_20261025_010":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=21",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدم",
                    "https://sina.birzeit.edu/qabas/lemma/202003141",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_035":
                self.assertEqual(entry["source_provenance"]["printed_page"], 318)
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=21",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/هلك",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نتج",
                ])
            elif entry["id"] == "editorial_daily_travel_20261025_020":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حول",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_039":
                self.assertEqual(entry["source_provenance"]["printed_page"], 69)
                self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura12-aya65.html", entry["sources"])
            elif entry["id"] == "editorial_daily_food_20261025_047":
                self.assertEqual(entry["source_provenance"]["printed_page"], 73)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/محرك-البحث/البهار"])
            elif entry["id"] == "editorial_daily_education_20261025_069":
                self.assertEqual(entry["source_provenance"]["printed_page"], 78)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خرج",
                    "https://islamport.com/l/mjm/5394/6378.htm",
                ])
            elif entry["id"] == "editorial_daily_education_20261025_077":
                self.assertEqual(entry["source_provenance"]["printed_page"], 82)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طبق"])
            elif entry["id"] == "editorial_daily_food_20261025_060":
                self.assertEqual(entry["source_provenance"]["printed_page"], 87)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدم"])
            elif entry["id"] == "editorial_daily_society_20261025_014":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (93, 97))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/هنأ",
                    "https://sina.birzeit.edu/qabas/lemma/202004171",
                    "https://www.arabicterminology.com/content/تهنئة-مفرد",
                ])
            elif entry["id"] == "editorial_daily_travel_20261025_010":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (106, 110))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمرك", "https://gstc.gov.sa/ar/Help/FAQs/Pages/FAQ_016.aspx"])
            elif entry["id"] == "editorial_procedures_20261025_023":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (107, 111))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جني"])
            elif entry["id"] == "editorial_daily_society_20261025_023":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (106, 110))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمع"])
            elif entry["id"] == "editorial_daily_travel_20261025_011":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (114, 118))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حدد'])
            elif entry["id"] == "editorial_daily_society_20261025_029":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (116, 120))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرف'])
            elif entry["id"] == "editorial_daily_food_20261025_045":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (117, 121))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حسو'])
            elif entry["id"] == "editorial_daily_education_20261025_003":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (119, 123))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حصص'])
            elif entry["id"] == "editorial_daily_education_20261025_046":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (120, 124))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حفظ'])
            elif entry["id"] == "editorial_daily_travel_20261025_022":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (121, 125))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حقب'])
            elif entry["id"] == "editorial_daily_education_20261025_064":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (130, 134))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خبر"])
            elif entry["id"] == "editorial_daily_society_20261025_033":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (130, 134))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خدم"])
            elif entry["id"] == "editorial_daily_travel_20261025_032":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (131, 135))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خرط",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/الخَرِيطةُ?exact_search=true",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_048":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (131, 135))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خسر"])
            elif entry["id"] == "editorial_daily_travel_20261025_054":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (137, 141))
                self.assertEqual(entry["sources"], [
                    'https://www.arabicacademy.gov.eg/ar/search_engine/roots/خيم',
                ])
            elif entry["id"] == "editorial_daily_education_20261025_015":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (141, 145))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/درج",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura2-aya228.html",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_007":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (167, 171))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/زمل"])
            elif entry["id"] == "editorial_daily_society_20261025_011":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (169, 173))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/زور"])
            elif entry["id"] == "editorial_daily_society_20261025_010":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (142, 146))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دعو"])
            elif entry["id"] == "editorial_daily_food_20261025_006":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (142, 146))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دقق"])
            elif entry["id"] == "editorial_daily_travel_20261025_050":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (143, 147))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دلل",
                    "https://quran.com/25/45",
                    "https://almougem.com/search.php?mdatabase=lmougem&query=%D8%AF%D9%84",
                ])
            elif entry["id"] == "editorial_daily_travel_20261025_005":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (156, 160))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/رصف', 'https://www.islamarchive.cc/maagem?search=رصف'])
            elif entry["id"] == "editorial_daily_food_20261025_035":
                self.assertEqual(entry["source_provenance"]["printed_page"], 199)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/صحن"])
            elif entry["id"] == "editorial_daily_travel_20261025_045":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (260, 265, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فندق'])
            elif entry["id"] == "editorial_daily_food_20261025_038":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (260, 265, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فنجان'])
            elif entry["id"] == "editorial_daily_food_20261025_056":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (257, 262, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فسد', 'https://quran.com/30/41', 'https://quran.com/5/64'])
            elif entry["id"] == "editorial_daily_society_20261025_050":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (251, 256, "left"))
                self.assertEqual(entry["sources"], ['https://thahabi.org/book/9275/read/141'])
            elif entry["id"] == "editorial_daily_society_20261025_052":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"]), (210, 214))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضمن"])
            elif entry["id"] == "editorial_daily_society_20261025_008":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["quran_reference"]), (211, 215, "51:24"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضيف",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura51-aya24.html",
                ])
            elif entry["id"] == "editorial_daily_food_20261025_036":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"]), (214, 218))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طبق",
                    "https://sunnah.com/bukhari:5426",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_079":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"]), (229, 234))
                self.assertEqual(source["cross_reference"], "عَدَلَ")
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدل"])
            elif entry["id"] == "editorial_daily_food_20261025_041":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_segment"]),
                                 (236, 241, "right_tail"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/علب"])
            elif entry["id"] == "editorial_daily_education_20261025_044":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (261, 266, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فهم"])
            elif entry["id"] == "editorial_daily_travel_20261025_037":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (264, 269, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرب'])
            elif entry["id"] == "editorial_daily_education_20261025_025":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (265, 270, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قمس'])
            elif entry["id"] == "editorial_daily_education_20261025_029":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (265, 270, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قعد', 'https://quran.com/2/127'])
            elif entry["id"] == "editorial_daily_society_20261025_003":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (268, 273, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرب'])
            elif entry["id"] == "editorial_daily_food_20261025_037":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (278, 283, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كأس", "https://quran.com/37/45"])
            elif entry["id"] == "editorial_daily_society_20261025_024":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (297, 300, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/أسس"])
            elif entry["id"] == "editorial_daily_travel_20261025_044":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (302, 305, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/تحف"])
            elif entry["id"] == "editorial_daily_education_20261025_032":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (304, 307, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/مثل'])
            elif entry["id"] == "editorial_daily_society_20261025_001":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (305, 308, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمع"])
            elif entry["id"] == "editorial_daily_education_20261025_004":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (306, 309, "left_top"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حضر'])
            elif entry["id"] == "editorial_daily_travel_20261025_003":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (307, 310, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حطط'])
            elif entry["id"] == "editorial_daily_education_20261025_072":
                self.assertEqual(entry["source_provenance"]["printed_page"], 308)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خبر"])
            elif entry["id"] == "editorial_daily_travel_20261025_055":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (309, 312, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/خيم'])
            elif entry["id"] == "editorial_daily_society_20261025_067":
                self.assertEqual(entry["source_provenance"]["printed_page"], 310)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مدد"])
            elif entry["id"] == "editorial_daily_education_20261025_007":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (310, 313, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/درس"])
            elif entry["id"] == "editorial_daily_education_20261025_017":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/رجع"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 312)
                self.assertEqual(entry["book_references"], [])
            elif entry["id"] == "editorial_daily_education_20261025_060":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (313, 316, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/رحل"])
            elif entry["id"] == "editorial_daily_food_20261025_044":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (314, 317, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرق", "https://sunnah.com/muslim:2625a"])
            elif entry["id"] == "editorial_daily_travel_20261025_049":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (314, 317, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ركز"])
            elif entry["id"] in ('editorial_daily_society_20261025_026',):
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (316, 319, "left"))
                roots = {'editorial_daily_society_20261025_026': ['سأل']}
                self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}" for root in roots[entry['id']]])
            elif entry["id"] in ('editorial_daily_travel_20261025_030', 'editorial_daily_travel_20261025_039', 'editorial_daily_society_20261025_081'):
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (316, 319, "left"))
                roots = {'editorial_daily_travel_20261025_030': ['سوف'], 'editorial_daily_travel_20261025_039': ['سفر', 'قوم', 'رحل'], 'editorial_daily_society_20261025_081': ['سوي', 'مثل', 'عدل', 'فوت']}
                self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}" for root in roots[entry['id']]])
            elif entry["id"] == "editorial_daily_education_20261025_061":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (318, 321, "right"))
                self.assertIn("unresolved_printed_example", source)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سوي",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبل",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نسب",
                    "https://turath.io/book/1046984?page=322",
                ])
            elif entry["id"] == "editorial_daily_education_20261025_049":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (320, 323, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/شرك"])
            elif entry["id"] in {"editorial_daily_education_20261025_028", "editorial_daily_society_20261025_046"}:
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (322, 325, "right"))
                root = "صلح" if entry["id"].endswith("_028") else "صرف"
                self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
            elif entry["id"] == "editorial_daily_travel_20261025_012":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (323, 326, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طير"])
            elif entry["id"] == "editorial_daily_food_20261025_001":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (323, 326, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طبخ"])
            elif entry["id"] == "editorial_daily_education_20261025_026":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["example_continuation_column"]), (326, 329, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عجم"])
            elif entry["id"] == "editorial_daily_food_20261025_072":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (326, 329, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدن'])
            elif entry["id"] == "editorial_daily_education_20261025_054":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (330, 333, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرن"])
            elif entry["id"] == "editorial_daily_education_20261025_002":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (331, 334, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرر"])
            elif entry["id"] == "editorial_daily_travel_20261025_023":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (332, 335, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قعد", "https://quran.com/54/55"])
            elif entry["id"] == "editorial_daily_education_20261025_021":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (333, 336, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كتب"])
            elif entry["id"] == "editorial_daily_food_20261025_031":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (334, 337, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كيل", "https://quran.ksu.edu.sa/tafseer/tabary/sura11-aya84.html"])
            elif entry["id"] in {"editorial_daily_travel_20261025_033", "editorial_daily_education_20261025_035"}:
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (335, 338, "left"))
                root = {"editorial_daily_travel_20261025_033": "ملح", "editorial_daily_education_20261025_035": "لحظ"}[entry["id"]]
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
            elif entry["id"] == "editorial_daily_education_20261025_018":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (336, 339, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لخص"])
            elif entry["id"] == "editorial_daily_education_20261025_019":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (336, 339, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لفف", "https://www.bookleaks.com/files/fhrst7/106.pdf#page=166"])
            elif entry["id"] == "editorial_daily_food_20261025_051":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (337, 340, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ملح"])
            elif entry["id"] == "editorial_daily_travel_20261025_024":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (338, 341, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرر"])
            elif entry["id"] == "editorial_daily_society_20261025_012":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (339, 342, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نسب"])
            elif entry["id"] == "editorial_daily_education_20261025_050":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (339, 342, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نقش"])
            elif entry["id"] == "editorial_daily_education_20261025_071":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (340, 343, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/منح"])
            elif entry["id"] == "editorial_daily_education_20261025_001":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (342, 345, "right"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نهج",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura5-aya48.html",
                ])
            elif entry["id"] == "editorial_daily_education_20261025_062":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (342, 345, "left"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مهر",
                    "https://www.islamweb.net/ar/library/content/125/2936/%D9%85-%D9%87-%D8%B1",
                ])
            elif entry["id"] == "editorial_daily_society_20261025_028":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مهن"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 344)
            elif entry["id"] == "editorial_daily_society_20261025_058":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وفق"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 345)
            elif entry["id"] == "editorial_daily_education_20261025_024":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وسع",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/دَائِرَةُ-المَعَارِف?exact_search=true",
                ])
                self.assertEqual(entry["source_provenance"]["printed_page"], 345)
            elif entry["id"] == "editorial_daily_travel_20261025_028":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وعد",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura11-aya81.html",
                    "https://www.arabdict.com/ar/عربي-عربي/مَوْعِد",
                ])
                self.assertEqual(entry["source_provenance"]["printed_page"], 346)
            elif entry["id"] == "editorial_daily_food_20261025_030":
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/وزن', 'https://quran.ksu.edu.sa/tafseer/tabary/sura6-aya152.html'])
                self.assertEqual(entry["source_provenance"]["printed_page"], 347)
            elif entry["id"] == "editorial_daily_society_20261025_044":
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/وزن', 'https://www.mof.gov.sa/ar/financial-and-economic-dictionary'])
                self.assertEqual(entry["source_provenance"]["printed_page"], 347)
            elif entry["id"] == "editorial_daily_travel_20261025_035":
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/وني', 'https://www.islamweb.com/ar/library/content/122/9198/وني', 'https://www.mofradat.com/1759/مِينَاء'])
                self.assertEqual(entry["source_provenance"]["printed_page"], 347)
            elif entry["id"] == "editorial_daily_education_20261025_016":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (352, 355, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نتج"])
            elif entry["id"] == "editorial_daily_education_20261025_042":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (358, 361, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نطق"])
            elif entry["id"] == "editorial_daily_travel_20261025_015":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["cross_reference"]), (366, 369, "هَبَطَ"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/هبط"])
            elif entry["id"] == "editorial_daily_food_20261025_049":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (362, 365, "right"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نكه",
                    "https://www.arabicterminology.com/content/نَكْهَة-مفرد",
                ])
            else:
                self.assertEqual(entry["sources"], [], lemma)
        indexed = {entry["arabic"] for entry in load_corpus()["entries"]}
        self.assertTrue(set(words).issubset(indexed))


if __name__ == "__main__":
    unittest.main()
