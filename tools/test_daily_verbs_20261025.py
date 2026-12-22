"""Editorial gate for independent Arabic-to-Arabic verb vocabulary, not textbook-collated."""
import json
import re
import unittest

from validate_dictionary import ROOT, load_corpus, textbook_position

FILES = [
    "assets/data/entries_verbs_home_20261025.json",
    "assets/data/entries_verbs_learning_20261025.json",
    "assets/data/entries_verbs_social_20261025.json",
    "assets/data/entries_verbs_nature_20261025.json",
]


class VerbLexiconTests(unittest.TestCase):
    def test_independent_verb_bundles(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text("utf-8"))
        entries = []
        for filename in FILES:
            self.assertIn(filename, manifest["files"])
            data = json.loads((ROOT / filename).read_text("utf-8"))
            self.assertEqual(data["schema_version"], 3)
            self.assertEqual(data["source_status"], "independent_original_unverified_against_books")
            self.assertGreaterEqual(len(data["entries"]), 50)
            entries.extend(data["entries"])
        self.assertGreaterEqual(len(entries), 220)
        self.assertEqual(len({e["arabic"] for e in entries}), len(entries))
        self.assertEqual(len({e["id"] for e in entries}), len(entries))
        self.assertGreaterEqual(sum(bool(e["additional_meanings_ar"]) for e in entries), 50)
        for e in entries:
            self.assertTrue(re.search(r"[\u064b-\u0652]", e["arabic"]), e["arabic"])
            self.assertGreaterEqual(len(e["meaning_ar"]), 32, e["arabic"])
            self.assertGreaterEqual(len(e["usage_note_ar"]), 20, e["arabic"])
            for ref in e["book_references"]:
                textbook_position(ref)
            if e["id"] == "editorial_verbs_home_20261025_080":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/مسك", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 30)
            elif e["id"] == "editorial_verbs_learning_20261025_076":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/جري", e["sources"])
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual(ref["printed_glossary_position"], 3)
                self.assertEqual(ref["printed_lesson_page"], 353)
            elif e["id"] == "editorial_verbs_learning_20261025_046":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ملو", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 31)
            elif e["id"] == "editorial_verbs_nature_20261025_062":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبت", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 32)
            elif e["id"] == "editorial_verbs_social_20261025_031":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/أنقذ", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 34)
            elif e["id"] == "editorial_verbs_home_20261025_049":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/وصد", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 36)
            elif e["id"] == "editorial_verbs_nature_20261025_013":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/اجتاز", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 40)
            elif e["id"] == "editorial_verbs_social_20261025_063":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/حوج", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 41)
            elif e["id"] in {"editorial_verbs_nature_20261025_035", "editorial_verbs_social_20261025_034"}:
                self.assertTrue(e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 41)
            elif e["id"] == "editorial_verbs_home_20261025_031":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمر", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 42)
            elif e["id"] == "editorial_verbs_learning_20261025_050":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/خصر", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 42)
            elif e["id"] == "editorial_verbs_social_20261025_041":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/روح", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 43)
            elif e["id"] == "editorial_verbs_home_20261025_009":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ردي", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 43)
            elif e["id"] == "editorial_verbs_social_20261025_067":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/أجر",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura28-aya26.html",
                ])
                self.assertEqual(e["source_provenance"]["printed_page"], 44)
            elif e["id"] == "editorial_verbs_social_20261025_084":
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثمر"])
                self.assertEqual(e["source_provenance"]["printed_page"], 44)
            elif e["id"] == "editorial_verbs_social_20261025_046":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حيي",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura7-aya127.html",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=175",
                ])
                self.assertEqual(e["source_provenance"]["printed_page"], 44)
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (3, 1, 8, 4, 174, 201, 149, 175))
            elif e["id"] == "editorial_verbs_nature_20261025_017":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دور",
                    "https://sunnah.com/bukhari:4662",
                ])
                self.assertEqual(e["source_provenance"]["printed_page"], 45)
            elif e["id"] == "editorial_verbs_nature_20261025_088":
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خرج"])
                self.assertEqual(e["source_provenance"]["printed_page"], 45)
            elif e["id"] == "editorial_verbs_home_20261025_013":
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/روح"])
                self.assertEqual(e["source_provenance"]["printed_page"], 45)
            elif e["id"] == "editorial_verbs_social_20261025_064":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/استغنى",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=65",
                ])
                ref, = (r for r in e["book_references"]
                        if (r.get("book"), r.get("part"), r.get("chapter")) == (4, 1, 3))
                self.assertEqual((textbook_position(ref), ref["pdf_lesson_page"]), (7, 65))
                self.assertEqual(e["source_provenance"]["printed_page"], 46)
            elif e["id"] == "editorial_verbs_social_20261025_106":
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/استقال", "https://khzanah.com/books/7517/text/ar/84"])
                self.assertEqual(e["source_provenance"]["printed_page"], 46)
            elif e["id"] == "editorial_verbs_social_20261025_005":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبل",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=48",
                ])
                self.assertEqual(e["source_provenance"]["printed_page"], 47)
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 2, "print_textbook_index_position"))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"], ref["pdf_lesson_page"]), (8, 22, 48))
            elif e["id"] in {"editorial_verbs_home_20261025_014", "editorial_verbs_learning_20261025_070"}:
                self.assertTrue(e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 47)
            elif e["id"] == "editorial_verbs_learning_20261025_040":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/سمع", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 48)
            elif e["id"] == "editorial_verbs_learning_20261025_062":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبط", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 48)
            elif e["id"] == "editorial_verbs_learning_20261025_069":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/نتج", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 48)
            elif e["id"] == "editorial_verbs_social_20261025_085":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/هلك", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 49)
                self.assertIn("retained_editorial_example_i3rab_reviewed", e["example_evidence"])
            elif e["id"] == "editorial_verbs_home_20261025_001":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/يقظ", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 49)
            elif e["id"] == "editorial_verbs_home_20261025_034":
                self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura3-aya106.html", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 49)
                self.assertEqual(e["example_evidence"].count("printed_source_example"), 2)
            elif e["id"] == "editorial_verbs_nature_20261025_052":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/شدد", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 50)
            elif e["id"] == "editorial_verbs_social_20261025_069":
                self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura9-aya111.html", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 50)
            elif e["id"] == "editorial_verbs_nature_20261025_036":
                self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura19-aya4.html", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 50)
                self.assertEqual(e["example_evidence"].count("printed_source_example"), 2)
            elif e["id"] == "editorial_verbs_home_20261025_015":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضجع", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 50)
            elif e["id"] == "editorial_verbs_social_20261025_038":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/طمأن", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 51)
            elif e["id"] == "editorial_verbs_learning_20261025_028":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عرض", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 51)
                self.assertEqual(e["example_evidence"].count("printed_source_example"), 2)
            elif e["id"] == "editorial_verbs_learning_20261025_031":
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرح"])
                self.assertEqual(e["source_provenance"]["printed_page"], 53)
            elif e["id"] == "editorial_verbs_learning_20261025_059":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبس", e["sources"])
                self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura57-aya13.html", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 53)
            elif e["id"] == "editorial_verbs_home_20261025_005":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/غسل", e["sources"])
                self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura4-aya43.html", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 52)
                self.assertEqual(e["example_evidence"].count("printed_source_example"), 2)
            elif e["id"] == "editorial_verbs_social_20261025_055":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عقد", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 51)
                self.assertEqual(e["example_evidence"].count("printed_source_example"), 1)
            elif e["id"] == "editorial_verbs_social_20261025_076":
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرض"])
                self.assertEqual(e["source_provenance"]["printed_page"], 53)
            elif e["id"] == "editorial_verbs_learning_20261025_093":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لحق",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سحب",
                ])
                self.assertEqual(e["source_provenance"]["printed_page"], 55)
            elif e["id"] == "editorial_verbs_nature_20261025_016":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لفت",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عرض",
                    "https://quran.com/11/81",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=23",
                ])
                self.assertEqual(e["source_provenance"]["printed_page"], 55)
                self.assertEqual(e["example_evidence"].count("printed_source_example"), 1)
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (3, 2, 9, 16, 207, 23))
            elif e["id"] == "editorial_verbs_nature_20261025_026":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمع",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حسر",
                    "https://quran.ksu.edu.sa/tafseer/katheer/sura33-aya53.html",
                ])
                self.assertEqual(e["source_provenance"]["printed_page"], 57)
            elif e["id"] in ("editorial_verbs_social_20261025_104", "editorial_verbs_nature_20261025_015"):
                self.assertEqual(e["source_provenance"]["printed_page"], 59)
                root = "نهي" if e["id"] == "editorial_verbs_social_20261025_104" else "حرف"
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root, e["sources"])
            elif e["id"] == "editorial_verbs_learning_20261025_007":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (3, 1, 1))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]), (3, 173, 200))
                self.assertNotIn("pdf_lesson_page", ref)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/درك", e["sources"])
            elif e["id"] == "editorial_verbs_nature_20261025_008":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 16))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"], ref["pdf_lesson_page"]), (43, 407, 201))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قفز", e["sources"])
                self.assertIn("وَثَبَ", e["additional_meanings_ar"][0])
                self.assertIn("السِّعْرُ", e["additional_meanings_ar"][1])
            elif e["id"] == "editorial_verbs_nature_20261025_056":
                self.assertEqual(e["source_provenance"]["printed_page"], 59)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/خفض", e["sources"])
            elif e["id"] == "editorial_verbs_nature_20261025_038":
                self.assertEqual(e["source_provenance"]["printed_page"],60)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/طفأ",e["sources"])
            elif e["id"] == "editorial_verbs_learning_20261025_095":
                self.assertEqual(e["source_provenance"]["printed_page"], 60)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/فصل", e["sources"])
            elif e["id"] == "editorial_verbs_nature_20261025_083":
                self.assertEqual(e["source_provenance"]["printed_page"], 62)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/كسر", e["sources"])
            elif e["id"] == "editorial_verbs_nature_20261025_079":
                self.assertEqual(e["source_provenance"]["printed_page"], 62)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/هور", e["sources"])
            elif e["id"] == "editorial_verbs_home_20261025_022":
                ref, = e["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "index",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page")),
                    (3, 2, 16, 67, 38, 201, 169),
                )
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=169",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/صَرَخَ?exact_search=true",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صرخ",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_029":
                ref, v4 = e["book_references"]
                self.assertEqual(tuple(v4[k] for k in ("book", "part", "chapter", "printed_glossary_position",
                                                         "pdf_glossary_page", "pdf_lesson_page")),
                                 (4, 1, 5, 24, 219, 119))
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "index",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page")),
                    (1, 2, 16, 41, 22, 260, 216),
                )
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1301_2.pdf#page=260",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1301_2.pdf#page=216",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/ساعد",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1301_2.pdf#page=217",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=119",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سعد",
                ])
            elif e["id"] in {"editorial_verbs_learning_20261025_034", "editorial_verbs_learning_20261025_085"}:
                ref, = e["book_references"]
                expected_position = 22 if e["id"].endswith("_034") else 18
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "printed_lesson_page", "pdf_lesson_page")),
                    (2, 1, 1, expected_position, 228, 15, 43),
                )
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=228", e["sources"])
            elif e["id"] == "editorial_verbs_home_20261025_064":
                ref, v4 = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 1, 2))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"]), (21, 65))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمل", e["sources"])
                self.assertEqual(
                    tuple(v4[k] for k in ("book", "part", "chapter", "source_type",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page", "printed_headword")),
                    (4, 2, 9, "print_textbook_index_position", 21, 218, 21, "حَمَلَ / يَحْمِلُ"),
                )
            elif e["id"] == "editorial_verbs_learning_20261025_029":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "index",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "printed_lesson_page", "pdf_lesson_page")),
                    (2, 1, 5, 100, 59, 229, 98, 126),
                )
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=126",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وفق",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=142",
                ])
            elif e["id"] == "editorial_verbs_learning_20261025_025":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 2, 90))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (55, 228, 33, 61))
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=68", e["sources"])
            elif e["id"] == "editorial_verbs_nature_20261025_001":
                ref, v4 = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 4, 76))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"]), (28, 228))
                self.assertNotIn("pdf_lesson_page", ref)
                self.assertNotIn("printed_lesson_page", ref)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/سير", e["sources"])
                self.assertEqual(
                    tuple(v4[k] for k in ("book", "part", "chapter", "source_type",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "printed_headword")),
                    (4, 2, 9, "print_textbook_index_position", 27, 218, "سار / يَسيرُ"),
                )
                self.assertEqual((v4["printed_lesson_page"], v4["pdf_lesson_page"]), (452, 236))
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=236", e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_050":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 5, 76))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (35, 229, 126))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=126",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رغب",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=129",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=130",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=142",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura2-aya130.html",
                    "https://quran-tafsir.net/hayyan/sura2-aya130.html",
                ])
            elif e["id"] in {"editorial_verbs_home_20261025_062", "editorial_verbs_social_20261025_052"}:
                ref, = e["book_references"]
                position, pdf, headword, root = (
                    (30, 161, "دَفَعَ / يَدْفَعُ", "دفع")
                    if e["id"].endswith("_062")
                    else (33, 157, "رَجَا / يَرْجُو", "رجو")
                )
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "index",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "printed_lesson_page", "pdf_lesson_page", "printed_headword")),
                    (2, 1, 6, 40 + position, position, 229, pdf - 28, pdf, headword),
                )
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229", e["sources"])
                self.assertIn(f"https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page={pdf}", e["sources"])
                self.assertIn(f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}", e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_077":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 7, 50))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (13, 229, 151, 179))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرض", e["sources"])
            elif e["id"] == "editorial_verbs_home_20261025_059":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 8, 57))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (23, 229, 168, 196))
                self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=197", e["sources"])
            elif e["id"] == "editorial_verbs_nature_20261025_059":
                ref, = e["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "printed_lesson_page", "pdf_lesson_page")),
                    (2, 2, 9, "print_textbook_index_position", 16, 228, 237, 31),
                )
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=228",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=31",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كون",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ألف",
                ])
            elif e["id"] == "editorial_verbs_learning_20261025_030":
                ref, = e["book_references"]
                self.assertEqual(
                    tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "printed_lesson_page", "pdf_lesson_page")),
                    (2, 2, 9, "print_textbook_index_position", 31, 228, 241, 35),
                )
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=228",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=35",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رفض",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبل",
                ])
            elif e["id"] == "editorial_verbs_learning_20261025_036":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 10))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (38, 228, 263, 57))
                self.assertEqual(ref["printed_headword"], "لاحَظَ / يُلاحِظُ")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/لحظ", e["sources"])
            elif e["id"] == "editorial_verbs_nature_20261025_011":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 10))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (51, 228, 260, 54))
                self.assertEqual(ref["printed_headword"], "نَزَلَ / يَنْزِلُ")
            elif e["id"] == "editorial_verbs_social_20261025_066":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (6, 228, 290, 84))
                self.assertEqual(ref["printed_headword"], "أَعارَ / يُعِيرُ")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عور", e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_003":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (28, 228, 280, 74))
                self.assertEqual(ref["printed_headword"], "رَحَّبَ / يُرَحِّبُ")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/رحب", e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_099":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (35, 228, 285, 79))
                self.assertEqual(ref["printed_headword"], "سَبَقَ / يَسْبِقُ")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/سبق", e["sources"])
            elif e["id"] == "editorial_verbs_learning_20261025_006":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (49, 228, 280, 74))
                self.assertEqual(ref["printed_headword"], "فَهِمَ / يَفْهَمُ")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/فهم", e["sources"])
            elif e["id"] == "editorial_verbs_learning_20261025_026":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 12))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_glossary_page"],
                                  ref["pdf_glossary_page"], ref["printed_lesson_page"],
                                  ref["pdf_lesson_page"]), (26, 434, 228, 302, 96))
                self.assertEqual(ref["printed_headword"], "حاوَرَ / يُحاوِرُ")
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (112, 116))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=228",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=96",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حور",
                    "https://quran.com/18/37",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_094":
                ref, added = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 14, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("نَفَّذَ / يُنَفِّذُ", 58, 435, 229, 355, 149))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=149",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نفذ",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نفد",
                    "https://iifa-aifi.org/wp-content/uploads/2025/11/20.%D9%85%D8%AC%D9%85%D9%88%D8%B9-%D8%B1%D8%B3%D8%A7%D8%A6%D9%84-%D8%A7%D9%84%D9%86%D8%AD%D9%88-%D9%88%D8%A7%D9%84%D9%84%D8%BA%D8%A9.pdf#page=270",
                ])
                self.assertEqual((added["book"], added["part"], added["chapter"], added["source_type"]),
                                 (3, 1, 6, "print_textbook_index_position"))
                self.assertEqual((added["printed_headword"], added["printed_glossary_position"],
                                  added["printed_glossary_page"], added["pdf_glossary_page"]),
                                 ("نَفَّذَ / يُنَفِّذُ", 46, 174, 201))
                self.assertIsNone(added.get("pdf_lesson_page"))
            elif e["id"] == "editorial_verbs_home_20261025_077":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 15, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("أَلْقَى / يُلْقِي", 11, 435, 229, 385, 179))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=179",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لقي",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_040":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 15, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("خافَ / يَخافُ", 24, 435, 229, 376, 170))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=170",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خوف",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura55-aya46.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura4-aya128.html",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/أمن",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_087":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 15, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("دَفَنَ / يَدْفِنُ", 26, 435, 229, 376, 170))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=170",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دفن",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_097":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 3, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("أَكْمَلَ / يُكْمِلُ", 11, 173, 200, 43, 69))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=69",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كمل",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_030":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 3, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("ذَابَ / يَذُوبُ", 21, 173, 200, 42, 68))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ذوب", e["sources"])
            elif e["id"] == "editorial_verbs_learning_20261025_089":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 4, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("أَتْقَنَ / يُتْقِنُ", 3, 173, 200, 63, 89))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/تقن", e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_049":
                ref, v4 = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 4, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("كَرِهَ / يَكْرَهُ", 37, 173, 200, 63, 89))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=89",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كره",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=21",
                    "https://quran.com/61/8",
                ])
                self.assertEqual(
                    tuple(v4[k] for k in ("book", "part", "chapter", "source_type",
                                          "printed_glossary_position", "pdf_glossary_page",
                                          "pdf_lesson_page", "printed_headword")),
                    (4, 2, 9, "print_textbook_index_position", 42, 218, 21, "كَرِهَ / يَكْرَهُ"),
                )
            elif e["id"] in {"editorial_verbs_learning_20261025_067", "editorial_verbs_home_20261025_065"}:
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 4, "print_textbook_index_position"))
                word, pos, pdf, root = {
                    "editorial_verbs_learning_20261025_067": ("مَيَّزَ / يُمَيِّزُ", 42, 89, "ميز"),
                    "editorial_verbs_home_20261025_065": ("نَقَلَ / يَنْقُلُ", 44, 88, "نقل"),
                }[e["id"]]
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (word, pos, 173, 200, pdf - 26, pdf))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=200",
                    f"https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page={pdf}",
                    f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_018":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 6, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("حَلَمَ / يَحْلُمُ", 25, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (None, None))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حلم",
                    "https://ablibrary.net/book_content/b/3500/145?lang=ar",
                ])
            elif e["id"] == "editorial_verbs_learning_20261025_033":
                ref, added = e["book_references"]
                self.assertEqual((added["book"], added["part"], added["chapter"], textbook_position(added),
                                  added["printed_lesson_page"], added["pdf_lesson_page"]),
                                 (3, 2, 13, 4, 292, 108))
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 7, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("أَرْشَدَ / يُرْشِدُ", 3, 174, 201))
                self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (128, 154))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/رشد", e["sources"])
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=154",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رشد",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=108",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_051":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 7, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("تَمَنَّى / يَتَمَنَّى", 17, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (128, 154))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=154",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مني",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura53-aya24.html",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_025":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 7, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("تَنَفَّسَ / يَتَنَفَّسُ", 18, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (201, 228))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=228",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نفس",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura81-aya18.html",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_021":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (3, 1, 8, 13, 174, 201, 149, 175))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/بكى",
                    "https://tafsir.app/lisan/بكي",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura9-aya82.html",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=175",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بكي",
                ])
            elif e["id"] in {"editorial_verbs_nature_20261025_086", "editorial_verbs_social_20261025_082",
                             "editorial_verbs_social_20261025_081"}:
                expected = {
                    "editorial_verbs_nature_20261025_086": (22, "حَفَرَ / يَحْفُرُ", None, None, "حفر"),
                    "editorial_verbs_social_20261025_082": (24, "خَسِرَ / يَخْسَرُ", 149, 175, "خسر"),
                    "editorial_verbs_social_20261025_081": (26, "رَبِحَ / يَرْبَحُ", 149, 175, "ربح"),
                }
                pos, form, print_page, pdf_page, root = expected[e["id"]]
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 8, "print_textbook_index_position"))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_headword"], ref["printed_glossary_page"],
                                  ref["pdf_glossary_page"], ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")),
                                 (pos, form, 174, 201, print_page, pdf_page))
                sources = [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=175",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root,
                ]
                if pos == 22:
                    sources.append("https://ibnalarabi.com/books/qamus-muhit.php?id=3094")
                    self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (120, 124))
                    sources.extend(["https://diwanalsunnah.com/ar/hadith/ibnmajah/2477", "https://dorar.net/h/BzrSOm9n/osoul"])
                    self.assertIn("يَحْفِرُ", ' '.join(e["grammar"]))
                if e["id"] == "editorial_verbs_social_20261025_082":
                    self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (131, 135))
                    sources.extend(["https://quran.com/22/11", "https://quran.ksu.edu.sa/tafseer/tabary/sura39-aya15.html"])
                self.assertEqual(e["sources"], sources)
            elif e["id"] == "editorial_verbs_social_20261025_011":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (3, 1, 8, 34, 148, 174))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=174",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شكر",
                ])
            elif e["id"] in {"editorial_verbs_social_20261025_044", "editorial_verbs_social_20261025_059"}:
                pos, root = (38, "غضب") if e["id"].endswith("_044") else (40, "قرر")
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (3, 2, 9, pos, 206, 22))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=22",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root,
                    *(["https://quran.com/48/6"] if pos == 38 else []),
                ])
                if pos == 38:
                    self.assertEqual(e["source_provenance"]["printed_page"], 247)
            elif e["id"] == "editorial_verbs_learning_20261025_068":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (3, 2, 10, 24, 226, 42))
                self.assertEqual(ref["printed_headword"], "رَبَطَ / يَرْبُطُ")
                self.assertIn("يَرْبُطُ", " ".join(e["grammar"]))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=42",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ربط",
                    "https://quran.com/18/14",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura18-aya14.html",
                    "https://lisan.digital/ar/kok/ربط/sozluk/lisan",
                    "https://lisan.digital/ar/kok/ربط/sozluk/esas",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_002":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (3, 2, 10, 46, 226, 42))
                self.assertEqual(ref["printed_headword"], "مَشَى / يَمْشِي")
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=42",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/مَشَى?exact_search=true",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مشي",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura25-aya63.html",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_045":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (3, 2, 10, 48, 226, 42))
                self.assertEqual(ref["printed_headword"], "مَلَأَ / يَمْلَأُ")
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=42",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ملأ",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura7-aya18.html",
                ])
            elif e["id"] == "editorial_verbs_learning_20261025_037":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (3, 2, 11, 22, 246, 62))
                self.assertEqual(ref["printed_headword"], "رَاقَبَ / يُرَاقِبُ")
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=62",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رقب",
                ])
            elif e["id"] in {"editorial_verbs_social_20261025_071", "editorial_verbs_nature_20261025_010"}:
                pos, headword, root = {
                    "editorial_verbs_social_20261025_071": (27, "سَاوَمَ / يُسَاوِمُ", "سوم"),
                    "editorial_verbs_nature_20261025_010": (33, "صَعِدَ / يَصْعَدُ", "صعد"),
                }[e["id"]]
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (3, 2, 11, pos, 246, 62))
                self.assertEqual(ref["printed_headword"], headword)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root, e["sources"])
            elif e["id"] in {"editorial_verbs_learning_20261025_024",
                              "editorial_verbs_social_20261025_054", "editorial_verbs_social_20261025_015",
                              "editorial_verbs_nature_20261025_075"}:
                pos, headword, root, pdf = {
                    "editorial_verbs_learning_20261025_024": (27, "رَدَّ / يَرُدُّ", "ردد", 83),
                    "editorial_verbs_social_20261025_054": (35, "ظَنَّ / يَظُنُّ", "ظنن", None),
                    "editorial_verbs_social_20261025_015": (36, "عَاتَبَ / يُعَاتِبُ", "عتب", 83),
                    "editorial_verbs_nature_20261025_075": (40, "غَمَرَ / يَغْمُرُ", "غمر", 83),
                }[e["id"]]
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")),
                                 (3, 2, 12, pos, 184 + pdf if pdf else None, pdf))
                self.assertEqual(ref["printed_headword"], headword)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root, e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_090":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref)),
                                 (3, 2, 13, 7))
                self.assertNotIn("pdf_lesson_page", ref)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/أسس", e["sources"])
            elif e["id"] == "editorial_verbs_learning_20261025_079":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (3, 2, 13, 28, 292, 108))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/حكم", e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_083":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (3, 2, 13, 54, 292, 108))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/كسب", e["sources"])
            elif e["id"] == "editorial_verbs_home_20261025_043":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref)),
                                 (3, 2, 14, 48))
                self.assertEqual(ref["printed_headword"], "سَكَبَ / يَسْكُبُ")
                self.assertNotIn("pdf_lesson_page", ref)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/سكب", e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_030":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (4, 1, 2, 16, 25, 43))
                self.assertEqual(ref["printed_headword"], "أعان / يُعِينَ")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عون", e["sources"])
            elif e["id"] == "editorial_verbs_learning_20261025_074":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (4, 1, 4, 30, 69, 87))
                self.assertEqual(ref["printed_headword"], "عَدّ / يَعُدّ")
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=87",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدد",
                    "https://quran.com/19/94",
                ])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (228, 233))
            elif e["id"] == "editorial_verbs_nature_20261025_025":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (4, 2, 10, 13, 259, 43))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=43",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرق",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura30-aya14.html",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_085":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (4, 2, 10, 26, 259, 43))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=43",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شقق",
                    "https://sunnah.com/bukhari:887",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura28-aya27.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura80-aya26.html",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_084":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (4, 2, 11, 26, 279, 63))
                self.assertEqual(ref["printed_headword"], "سَقَطَ / يسقُطُ")
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=63",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سقط",
                ])
                self.assertIn("مُقَارَبَةِ السُّقُوطِ", e["usage_note_ar"])
            elif e["id"] == "editorial_verbs_learning_20261025_066":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual(
                    (ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"]),
                    (4, 2, 12, 37),
                )
                self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"]), (434, 218))
                self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (301, 85))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=85",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صنف",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_079":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"]), (4, 2, 15, 25))
                self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (435, 219, 377, 161))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=161",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لمس",
                    "https://quran.com/72/8",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_076":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"]), (4, 2, 16, 20))
                self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (435, 219, 399, 183))
                self.assertIn("يَجْرُفُ", " ".join(e["grammar"]))
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جرف",
                    "https://islamweb.net/ar/library/content/122/1267/جرف",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_049":
                self.assertEqual(e["book_references"], [])
                self.assertEqual(e["source_provenance"]["printed_page"], 67)
                self.assertEqual(e["sources"], [
                    "https://almougem.com/search.php?mdatabase=lmougem&query=برق",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_068":
                self.assertEqual(e["source_provenance"]["printed_page"], 70)
                self.assertIn("https://quran.ksu.edu.sa/tafseer/tabary/sura100-aya9.html", e["sources"])
            elif e["id"] == "editorial_verbs_social_20261025_101":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (75, 79))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/تبع"])
            elif e["id"] == "editorial_verbs_learning_20261025_091":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (78, 82))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خصص"])
            elif e["id"] == "editorial_verbs_nature_20261025_021":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (79, 83))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دفق"])
            elif e["id"] == "editorial_verbs_social_20261025_057":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (80, 84))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ردد"])
            elif e["id"] == "editorial_verbs_nature_20261025_022":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (81, 85))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سرب"])
            elif e["id"] == "editorial_verbs_home_20261025_083":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (83, 87))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عثر"])
            elif e["id"] in {"editorial_verbs_nature_20261025_091", "editorial_verbs_nature_20261025_092"}:
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (85, 89))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + ("فجر" if e["id"].endswith("_091") else "غلغل")])
            elif e["id"] == "editorial_verbs_social_20261025_028":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (86, 90))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قسم",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura27-aya49.html",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_057":
                self.assertEqual(e["source_provenance"]["printed_page"], 87)
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/محرك-البحث/تَقَلَّبَ?exact_search=true"])
            elif e["id"] in {"editorial_verbs_nature_20261025_043", "editorial_verbs_nature_20261025_059"}:
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (88, 92))
                root = "لألأ" if e["id"].endswith("_043") else "كون"
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
            elif e["id"] == "editorial_verbs_home_20261025_004":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (91, 95))
                self.assertEqual(e["source_provenance"]["quran_reference"], "75:33")
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مطو",
                    "https://islamweb.net/ar/library/content/122/7897/مطا",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura75-aya33.html",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_023":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (91, 95))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نثر"])
            elif e["id"] == "editorial_verbs_home_20261025_024":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (93, 97))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نهد"])
            elif e["id"] == "editorial_verbs_learning_20261025_044":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (93, 97))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/هجو"])
            elif e["id"] == "editorial_verbs_learning_20261025_027":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (99, 103))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جدل",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura58-aya1.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura4-aya109.html",
                ])
            elif e["id"] == "editorial_verbs_learning_20261025_075":
                self.assertEqual(e["source_provenance"]["printed_page"], 103)
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جرب"])
            elif e["id"] == "editorial_verbs_nature_20261025_004":
                self.assertEqual(e["source_provenance"]["printed_page"], 103)
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جري",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura36-aya38.html",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_071":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (105, 109))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جفف",
                    "https://www.islamweb.net/ar/library/content/122/1364/جفف",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_069":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (106, 110))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمع",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura104-aya2.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura3-aya173.html",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_007":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (112, 116))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حبو"])
            elif e["id"] == "editorial_verbs_nature_20261025_094":
                self.assertEqual(e["book_references"], [])
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (113, 117))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حجب"])
            elif e["id"] == "editorial_verbs_learning_20261025_055":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (115, 119))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرر"])
            elif e["id"] == "editorial_verbs_social_20261025_043":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (117, 121))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حزن', 'https://quran.com/9/40'])
            elif e["id"] == "editorial_verbs_learning_20261025_073":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (117, 121))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حسب'])
            elif e["id"] == "editorial_verbs_learning_20261025_088":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (117, 121))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حسن', 'https://dorar.net/h/iAB84gFu/osoul', 'https://dorar.net/h/hDjq9rrt/osoul'])
            elif e["id"] == "editorial_verbs_learning_20261025_097":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (119, 123))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حضر', 'https://quran.com/4/8'])
            elif e["id"] == "editorial_verbs_learning_20261025_008":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (120, 124))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حفظ', 'https://quran.com/37/7'])
            elif e["id"] == "editorial_verbs_learning_20261025_065":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (122, 126))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حلل"])
            elif e["id"] == "editorial_verbs_social_20261025_032":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (124, 128))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمي', 'https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمو', 'https://www.islamweb.net/ar/library/content/122/1912/حما'])
            elif e["id"] == "editorial_verbs_home_20261025_071":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (129, 133))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خبأ",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/خَبَّأَ?exact_search=true",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_045":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (130, 134))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خجل", "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/المعجم-الوسيط-19/خجل?exact_search=true"])
            elif e["id"] in {"editorial_verbs_home_20261025_060", "editorial_verbs_social_20261025_093"}:
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (134, 138))
                root = {"editorial_verbs_home_20261025_060": "خفض", "editorial_verbs_social_20261025_093": "خطط"}[e["id"]]
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
            elif e["id"] == "editorial_verbs_nature_20261025_018":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (138, 142))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دور"])
            elif e["id"] == "editorial_verbs_social_20261025_033":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (139, 143))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دفع", "https://quran.com/22/38"])
            elif e["id"] == "editorial_verbs_learning_20261025_003":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (141, 145))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/درس",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura34-aya44.html",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_007":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (141, 145))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دعو",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura41-aya33.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura40-aya60.html",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_013":
                provenance = e["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (148, 152, "right_top"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ذمم",
                    "https://islamweb.net/ar/library/content/122/2955/ذمم",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_042":
                provenance = e["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (155, 159, "left_top"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/رشش"])
            elif e["id"] == "editorial_verbs_learning_20261025_077":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (156, 160))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/رصد'])
            elif e["id"] == "editorial_verbs_nature_20261025_003":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (160, 164))
                self.assertEqual(e["sources"], [
                    'https://www.arabicacademy.gov.eg/ar/search_engine/roots/ركض',
                    'https://islamweb.net/ar/library/content/122/3257/ركض',
                    'https://quran.ksu.edu.sa/tafseer/tabary/sura38-aya42.html',
                    'https://quran.ksu.edu.sa/tafseer/tabary/sura21-aya12.html',
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_006":
                provenance = e["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]),
                                 (165, 169, "left"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زحف",
                    "https://quran.com/al-anfal/15",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura8-aya15.html",
                ])
                self.assertEqual(e["example_evidence"][2], "printed_quran_excerpt")
            elif e["id"] == "editorial_verbs_nature_20261025_063":
                printed = e["source_provenance"]
                self.assertEqual((printed["printed_page"], printed["pdf_page"], printed["print_column"]),
                                 (166, 170, "right"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زرع",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura12-aya47.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura39-aya21.html",
                ])
            elif e["id"] == "editorial_verbs_learning_20261025_022":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (170, 174, "7:187; 79:42"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سأل",
                    "https://quran.com/al-araf/187", "https://quran.com/an-naziat/42",
                    "https://sunna.alifta.gov.sa/BookToc/ViewMatnPage?bookId=12&mainId=304293",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_063":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (175, 179, "54:48"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سحب",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura54-aya48.html",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_037":
                self.assertEqual(e["source_provenance"]["printed_page"], 193)
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شكك",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura11-aya62.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura40-aya34.html",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_044":
                self.assertEqual(e["source_provenance"]["printed_page"], 198)
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صبب",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura80-aya25.html",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_080":
                self.assertEqual(e["source_provenance"]["printed_page"], 201)
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صرف",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura7-aya146.html",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_040":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (217, 221, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طلع"])
            elif e["id"] == "editorial_verbs_home_20261025_056":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (217, 221, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طلي"])
            elif e["id"] == "editorial_verbs_home_20261025_075":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (227, 232, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عثر"])
            elif e["id"] == "editorial_verbs_learning_20261025_021":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (231, 236, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عرف"])
            elif e["id"] == "editorial_verbs_home_20261025_027":
                pr = e["source_provenance"]
                self.assertEqual((pr["printed_page"], pr["pdf_page"], pr["print_column"]), (234, 239, "right"))
                self.assertEqual(e["example_evidence"][0], "printed_hadith_excerpt")
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عطس",
                    "https://sunnah.com/muslim:2992",
                    "https://www.islamweb.net/ar/library/content/123/3320/فصل-العين",
                ])
            elif e["id"] in {"editorial_verbs_home_20261025_058", "editorial_verbs_learning_20261025_005"}:
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_segment"]),
                                 (236, 241, "left"))
                expected = {
                    "editorial_verbs_home_20261025_058": ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/علق"],
                    "editorial_verbs_learning_20261025_005": [
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/علم",
                        "https://quran.com/2/32",
                        "https://quran.com/96/4-5",
                    ],
                }
                self.assertEqual(e["sources"], expected[e["id"]])
            elif e["id"] == "editorial_verbs_home_20261025_041":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (243, 248, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غبر"])
            elif e["id"] == "editorial_verbs_social_20261025_042":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (255, 260, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرح', 'https://quran.com/30/4'])
            elif e["id"] == "editorial_verbs_learning_20261025_020":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (257, 262, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فسر', 'https://quran.com/25/33'])
            elif e["id"] == "editorial_verbs_learning_20261025_051":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (257, 262, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فصل', 'https://quran.com/17/12'])
            elif e["id"] == "editorial_verbs_social_20261025_061":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (258, 263, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فضل', 'https://quran.com/2/253'])
            elif e["id"] == "editorial_verbs_home_20261025_076":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (259, 264, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فقد', 'https://quran.com/12/72'])
            elif e["id"] == "editorial_verbs_home_20261025_070":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (256, 261, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرق",
                                                "https://quran.com/20/94"])
            elif e["id"] == "editorial_verbs_home_20261025_047":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (253, 258, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فتح",
                                                "https://quran.com/48/1"])
            elif e["id"] == "editorial_verbs_social_20261025_072":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (252, 257, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فاوض'])
            elif e["id"] == "editorial_verbs_nature_20261025_074":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (252, 257, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فيض', 'https://quran.com/5/83'])
            elif e["id"] == "editorial_verbs_nature_20261025_041":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (245, 250, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غرب",
                                                "https://quran.com/18/86",
                                                "https://quran.ksu.edu.sa/tafseer/baghawy/sura18-aya86.html"])
            elif e["id"] in {"editorial_verbs_home_20261025_016", "editorial_verbs_social_20261025_010",
                              "editorial_verbs_nature_20261025_032"}:
                p = e["source_provenance"]
                expected = {"editorial_verbs_home_20261025_016": ("right", "غفو", None),
                            "editorial_verbs_social_20261025_010": ("right", "غفر", "https://quran.com/38/25"),
                            "editorial_verbs_nature_20261025_032": ("left", "غلي", "https://quran.com/44/45")}
                column, root, addition = expected[e["id"]]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (248, 253, column))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root]
                                                + ([addition] if addition else []))
            elif e["id"] == "editorial_verbs_learning_20261025_006":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (261, 266, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فهم"])
            elif e["id"] == "editorial_verbs_learning_20261025_072":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (264, 269, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قيس'])
            elif e["id"] == "editorial_verbs_social_20261025_035":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (267, 272, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدر"])
            elif e["id"] == "editorial_verbs_learning_20261025_001":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (268, 273, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرأ', 'https://quran.com/96/1'])
            elif e["id"] == "editorial_verbs_social_20261025_039":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (274, 279, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قلق'])
            elif e["id"] == "editorial_verbs_learning_20261025_002":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (281, 286, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كتب', 'https://quran.com/2/183'])
            elif e["id"] in {"editorial_verbs_learning_20261025_015", "editorial_verbs_nature_20261025_084"}:
                p = e["source_provenance"]
                root, column = ("كرر", "right") if e["id"].endswith("_015") else ("كسر", "left")
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (283, 288, column))
                self.assertEqual(e["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
            elif e["id"] == "editorial_verbs_home_20261025_039":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (287, 292, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كنس"])
            elif e["id"] == "editorial_verbs_social_20261025_014":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (290, 295, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لوم"])
            elif e["id"] == "editorial_verbs_social_20261025_100":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (291, 296, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لحق"])
            elif e["id"] == "editorial_verbs_learning_20261025_049":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (292, 296, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/لخص'])
            elif e["id"] == "editorial_verbs_learning_20261025_043":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (293, 297, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/لفظ', 'https://quran.com/50/18'])
            elif e["id"] == "editorial_verbs_nature_20261025_044":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (294, 297, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لمع"])
            elif e["id"] == "editorial_verbs_learning_20261025_014":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (299, 302, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرس"])
            elif e["id"] == "editorial_verbs_social_20261025_012":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (310, 313, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مدح"])
            elif e["id"] == "editorial_verbs_home_20261025_040":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (318, 321, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مسح", "https://quran.ksu.edu.sa/tafseer/tabary/sura5-aya6.html"])
            elif e["id"] == "editorial_verbs_nature_20261025_061":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (351, 354, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبت"])
            elif e["id"] == "editorial_verbs_learning_20261025_035":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (351, 354, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبه"])
            elif e["id"] == "editorial_verbs_social_20261025_086":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (352, 355, "right"))
                self.assertEqual(p["evidence_scope"], "printed_examples_only_not_standalone_headword")
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نتج"])
            elif e["id"] == "editorial_verbs_home_20261025_085":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (352, 355, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نجو", "https://quran.com/12/45"])
            elif e["id"] == "editorial_verbs_learning_20261025_080":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (352, 355, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نجح"])
            elif e["id"] == "editorial_verbs_learning_20261025_032":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (357, 360, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نصح", "https://quran.com/7/79"])
            elif e["id"] == "editorial_verbs_learning_20261025_058":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (356, 359, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر"])
            elif e["id"] == "editorial_verbs_learning_20261025_009":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (355, 358, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نسو", "https://quran.com/2/286"])
            elif e["id"] == "editorial_verbs_nature_20261025_077":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (353, 356, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نحت", "https://quran.com/37/95"])
            elif e["id"] == "editorial_verbs_learning_20261025_042":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (357, 360, "left"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نطق",
                    "https://quran.com/53/3",
                    "https://quran.com/27/85",
                    "https://quran.com/77/35",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_038":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (358, 361, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نظف"])
            elif e["id"] == "editorial_verbs_social_20261025_092":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (358, 361, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نظم"])
            elif e["id"] == "editorial_verbs_nature_20261025_060":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (362, 365, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نمو"])
            elif e["id"] == "editorial_verbs_learning_20261025_054":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (360, 363, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نقح"])
            elif e["id"] in {"editorial_verbs_nature_20261025_093", "editorial_verbs_social_20261025_094"}:
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (359, 362, "left"))
                expected = ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نفذ"]
                if e["id"] == "editorial_verbs_nature_20261025_093":
                    expected.append("https://quran.com/55/33")
                self.assertEqual(e["sources"], expected)
            elif e["id"] == "editorial_verbs_nature_20261025_050":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (366, 369, "left"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/هبب",
                    "https://almougem.com/search.php?mdatabase=lmougem&query=هبّ",
                ])
            elif e["id"] == "editorial_verbs_nature_20261025_053":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (367, 370, "left"))
                self.assertEqual(p["text_status"], "printed_example_ending_requires_review")
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/هدأ"])
            elif e["id"] == "editorial_verbs_home_20261025_002":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (363, 366, "left"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نهض"])
            elif e["id"] == "editorial_verbs_nature_20261025_005":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (369, 372, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/هرول"])
            elif e["id"] == "editorial_verbs_social_20261025_089":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (368, 371, "right"))
                self.assertTrue(p["hadith_parallel_wording_differs"])
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/هدم",
                    "https://dorar.net/h/euQJWF5U/osoul",
                    "https://dorar.net/h/QUoDZ4gs/osoul",
                ])
            elif e["id"] == "editorial_verbs_home_20261025_023":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"], p["quran_reference"]),
                                 (371, 374, "right", "20:108"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/همس",
                    "https://quran.com/ar/taha/108/tafsirs/ar-tafsir-al-tabari",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_102":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (374, 377, "right"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وصل",
                    "https://sina.birzeit.edu/qabas/lemma/202002000",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_004":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"], p["quran_reference"]),
                                 (376, 379, "left", "93:3"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ودع",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura93-aya3.html",
                ])
            elif e["id"] in {"editorial_verbs_nature_20261025_009", "editorial_verbs_social_20261025_036"}:
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (375, 378, "right"))
                if e["id"] == "editorial_verbs_nature_20261025_009":
                    expected = ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وثب"]
                else:
                    expected = [
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وثق",
                        "https://ablibrary.net/book_content/b/3498/371?lang=ar",
                    ]
                self.assertEqual(e["sources"], expected)
            elif e["id"] == "editorial_verbs_nature_20261025_070":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (384, 386, "right"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/يبس",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura6-aya59.html",
                ])
            elif e["id"] == "editorial_verbs_social_20261025_048":
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/12383/12383.pdf#page=9",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=212",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=213",
                    "https://www.islamweb.net/ar/library/content/122/1556/",
                    "https://quran.ksu.edu.sa/tafseer/baghawy/sura89-aya20.html",
                ])
                self.assertIn("مُحَبٌّ", " ".join(e["grammar"]))
            else:
                self.assertEqual(e["sources"], [], e["arabic"])
            for key in ("grammar", "collocations", "examples_ar"):
                self.assertTrue(e[key], e["arabic"])
            for key in ("synonyms", "antonyms", "additional_meanings_ar"):
                self.assertIsInstance(e[key], list)
            self.assertIn("الْمُضَارِعُ", " ".join(e["grammar"]), e["arabic"])
            fields = [e["arabic"], e["meaning_ar"], e["usage_note_ar"]]
            for key in ("grammar", "collocations", "examples_ar", "additional_meanings_ar"):
                fields += e[key]
            self.assertIsNone(re.search(r"[A-Za-zА-Яа-яЁё]", " ".join(fields)), e["arabic"])
        words = {e["arabic"] for e in load_corpus()["entries"]}
        self.assertTrue({e["arabic"] for e in entries}.issubset(words))

if __name__ == "__main__":
    unittest.main()
