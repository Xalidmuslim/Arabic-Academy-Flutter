"""Structural acceptance for independently written Arabic noun vocabulary.

No textbook chapter attribution is implied. Check does not build APK.
"""
import json
import re
import unittest
from validate_dictionary import ROOT, load_corpus, textbook_position

CHUNKS = [
    "assets/data/entries_nouns_health_20261025.json",
    "assets/data/entries_nouns_education_20261025.json",
    "assets/data/entries_nouns_environment_20261025.json",
    "assets/data/entries_nouns_transport_20261025.json",
    "assets/data/entries_nouns_commerce_20261025.json",
    "assets/data/entries_nouns_technology_20261025.json",
    "assets/data/entries_nouns_community_20261025.json"
]
DIACRITICS = re.compile(r"[\u064b-\u0652]")
UNEXPECTED = re.compile(r"[A-Za-zА-Яа-яЁё]")

class IndependentNounVocabularyTest(unittest.TestCase):
    def test_seven_complete_batches(self):
        manifest=json.loads((ROOT/"assets/data/corpus_manifest.json").read_text("utf-8"))
        entries=[]
        for filename in CHUNKS:
            self.assertIn(filename, manifest["files"])
            part=json.loads((ROOT/filename).read_text("utf-8"))
            self.assertEqual(part["schema_version"],3)
            self.assertEqual(part["source_status"],"independent_editorial_nouns_not_book_collated")
            self.assertGreaterEqual(len(part["entries"]),130,filename)
            entries+=part["entries"]
        self.assertGreaterEqual(len(entries),1100)
        self.assertEqual(len(entries),len({item["arabic"] for item in entries}))
        self.assertEqual(len(entries),len({item["id"] for item in entries}))
        for entry in entries:
            lemma=entry["arabic"]
            self.assertRegex(lemma,DIACRITICS)
            self.assertGreaterEqual(len(entry["meaning_ar"]),25,lemma)
            self.assertGreaterEqual(len(entry["usage_note_ar"]),15,lemma)
            for field in ("grammar","collocations","examples_ar"):
                self.assertTrue(entry[field],lemma)
            for ref in entry["book_references"]:
                if ref["source_type"] == "print_textbook_lesson_word":
                    pages = {
                        "ind_noun_education_20261025_123": 209,
                        "ind_noun_education_20261025_124": 209,
                        "ind_noun_education_20261025_125": 209,
                        "ind_noun_education_20261025_126": 209,
                        "ind_noun_education_20261025_128": 210,
                    }
                    page = pages[entry["id"]]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 1, 7))
                    self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                     (page - 22, page))
                    self.assertTrue(ref["source_url"].endswith(f".pdf#page={page}"))
                    self.assertNotIn("printed_glossary_position", ref)
                    self.assertEqual(ref["verified_textbook_witness_type"],
                                     "explicit_orthography_column_label")
                    self.assertTrue(ref["editorial_authority_urls"])
                else:
                    textbook_position(ref)
            if entry["id"] in {"ind_noun_health_20261025_047", "ind_noun_health_20261025_075"}:
                self.assertTrue(any(url.startswith("https://www.arabicacademy.gov.eg/") for url in entry["sources"]))
                self.assertEqual(entry["source_provenance"]["printed_page"], 30)
            elif entry["id"] == "ind_noun_community_20261026_096":
                self.assertTrue(entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 42)
            elif entry["id"] == "ind_noun_education_20261025_098":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ربط", entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 43)
            elif entry["id"] == "ind_noun_education_20261025_051":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثني"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 44)
            elif entry["id"] == "ind_noun_commerce_20261026_045":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثمر"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 44)
            elif entry["id"] == "ind_noun_community_20261026_127":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبل"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 47)
            elif entry["id"] == "ind_noun_community_20261026_062":
                self.assertTrue(entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 48)
            elif entry["id"] == "ind_noun_education_20261025_038":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبس"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 53)
            else:
                if entry["id"] == "ind_noun_commerce_20261026_024":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 13))
                    self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"]), (8, 219))
                    self.assertNotIn("pdf_lesson_page", ref)
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/علن",
                    ])
                elif entry["id"] == "ind_noun_commerce_20261026_076":
                    self.assertEqual(entry["sources"], [
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لزم",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خلل",
                    ])
                    self.assertEqual(entry["source_provenance"]["printed_page"], 55)
                elif entry["id"] == "ind_noun_health_20261025_101":
                    self.assertEqual(entry["sources"], [
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لهب",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وقد",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خمد",
                        "https://www.mayoclinic.org/ar/diseases-conditions/pneumonitis/symptoms-causes/syc-20352623",
                    ])
                    self.assertEqual(entry["source_provenance"]["printed_page"], 55)
                    self.assertEqual(entry["source_provenance"]["cross_reference"], "الْتَهَبَ")
                elif entry["id"] == "ind_noun_community_20261026_110":
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نخب"])
                    self.assertEqual(entry["source_provenance"]["printed_page"], 57)
                    self.assertEqual(entry["source_provenance"]["cross_reference"], "اِنْتَخَبَ")
                elif entry["id"] == "ind_noun_education_20261025_059":
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/محن"])
                    self.assertEqual(entry["source_provenance"]["printed_page"], 56)
                elif entry["id"] == "ind_noun_environment_20261026_157":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 63)
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/بأر", entry["sources"])
                elif entry["id"] == "ind_noun_health_20261025_139":
                    self.assertEqual(lemma, "هَضْمٌ")
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=201",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=128",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/هضم",
                        "https://www.islamweb.net/ar/library/content/122/8680/هضم",
                    ])
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual(ref["printed_glossary_position"], 75)
                    self.assertEqual(ref["printed_lesson_page"], 312)
                elif entry["id"] == "ind_noun_education_20261025_161":
                    self.assertEqual(lemma, "ضِدٌّ")
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=201",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=148",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضدد",
                        "https://quran.ksu.edu.sa/tafseer/tabary/sura19-aya82.html",
                    ])
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual(ref["printed_glossary_position"], 19)
                    self.assertEqual(ref["printed_lesson_page"], 332)
                elif entry["id"] == "ind_noun_education_20261025_005":
                    self.assertEqual(lemma, "عَامٌ دِرَاسِيٌّ")
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=258",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=186",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/درس",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عوم",
                    ])
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 1, 7))
                    self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"]), (25, 164))
                elif entry["id"] == "ind_noun_education_20261025_008":
                    self.assertEqual(lemma, "مَادَّةٌ دِرَاسِيَّةٌ")
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=258",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=186",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مدد",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/درس",
                    ])
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 1, 7))
                    self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"]), (39, 164))
                elif entry["id"] == "ind_noun_education_20261025_009":
                    self.assertEqual(lemma, "جَدْوَلٌ دِرَاسِيٌّ")
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=258",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=186",
                        "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/جدول",
                    ])
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 1, 7))
                    self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"]), (13, 164))
                elif entry["id"] == "ind_noun_technology_20261026_069":
                    self.assertIn("https://www.islamarchive.cc/maagem?search=فيديو", entry["sources"])
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual(ref["printed_glossary_position"], 27)
                    self.assertEqual(ref["printed_lesson_page"], 333)
                elif entry["id"] in {
                    "ind_noun_commerce_20261026_143",
                    "ind_noun_commerce_20261026_144",
                }:
                    tenant = entry["id"].endswith("_143")
                    self.assertEqual(lemma, "مُسْتَأْجِرٌ" if tenant else "مُؤَجِّرٌ")
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=257",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=80",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/أجر",
                    ])
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual(ref["printed_glossary_position"], 47 if tenant else 43)
                    self.assertEqual(ref["printed_lesson_page"], 58)
                elif entry["id"] == "ind_noun_transport_20261026_109":
                    self.assertEqual(lemma, "جَوَازُ سَفَرٍ")
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 11))
                    self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"]), (14, 297))
                    self.assertEqual(entry["sources"][0], "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جوز")
                    self.assertEqual([url.rsplit("#page=", 1)[-1] for url in entry["sources"][1:]], ["259", "81", "80", "86"])
                    self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (108, 112))
                elif entry["id"] == "ind_noun_environment_20261026_064":
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 1, 2))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"]), (29, 65))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/صحر", entry["sources"])
                elif entry["id"] == "ind_noun_community_20261026_194":
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 3, 79))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]), (38, 228, 55, 83))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/طفل", entry["sources"])
                elif entry["id"] == "ind_noun_transport_20261026_027":
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 4, 66))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (17, 228, 109))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/دور", entry["sources"])
                elif entry["id"] == "ind_noun_education_20261025_001":
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 5, 71))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (30, 229, 139))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=139",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حضن",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=140",
                    ])
                elif entry["id"] in {"ind_noun_education_20261025_002", "ind_noun_education_20261025_072"}:
                    nursery = entry["id"].endswith("_002")
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 5, 77 if nursery else 75))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (36 if nursery else 34, 229, 139))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=139",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + ("روض" if nursery else "دكتوراه"),
                    ])
                elif entry["id"] == "ind_noun_community_20261026_038":
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual(
                        tuple(ref[key] for key in ("book", "part", "chapter", "index",
                                                   "printed_glossary_position", "pdf_glossary_page",
                                                   "printed_lesson_page", "pdf_lesson_page")),
                        (2, 1, 6, 56, 16, 229, 120, 148),
                    )
                    self.assertEqual(entry["sources"], [
                        "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/بطل",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=148",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بطل",
                    ])
                elif entry["id"] == "ind_noun_education_20261025_071":
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 5, 92))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (51, 229, 139))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=139",
                        "https://cu.edu.eg/ar//Graduate_Programs",
                        "https://www.arabeast.edu.sa/ar/admission-reg/admission-steps/master",
                    ])
                elif entry["id"] == "ind_noun_commerce_20261026_075":
                    ref, awards = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual(
                        tuple(ref[k] for k in ("book", "part", "chapter", "index",
                                              "printed_glossary_position", "pdf_glossary_page",
                                              "printed_lesson_page", "pdf_lesson_page")),
                        (2, 1, 6, 76, 36, 229, 125, 153),
                    )
                    self.assertEqual(ref["printed_headword"], "شَرْط")
                    self.assertEqual(awards["source_type"], "print_textbook_index_position")
                    self.assertEqual(tuple(awards[k] for k in ("book", "part", "chapter", "index",
                                                               "printed_glossary_position", "pdf_glossary_page",
                                                               "printed_lesson_page", "pdf_lesson_page")),
                                     (2, 1, 8, 62, 28, 229, 173, 201))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=153",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شرط",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=201",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=207",
                        "https://sunnah.com/bukhari:2731",
                    ])
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"]), (190, 194))
                elif entry["id"] == "ind_noun_commerce_20261026_036":
                    ref, = entry["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 8, 69))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]), (35, 229, 173, 201))
                    self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=202", entry["sources"])
                elif entry["id"] == "ind_noun_transport_20261026_090":
                    ref, = entry["book_references"]
                    self.assertEqual(
                        tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                              "printed_glossary_position", "pdf_glossary_page",
                                              "printed_lesson_page", "pdf_lesson_page")),
                        (2, 2, 9, "print_textbook_index_position", 33, 228, 237, 31),
                    )
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=228",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=31",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سفن",
                        "https://quran.com/18/79",
                    ])
                elif entry["id"] == "ind_noun_technology_20261026_006":
                    ref, = entry["book_references"]
                    self.assertEqual(
                        tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                              "printed_glossary_position", "pdf_glossary_page",
                                              "printed_lesson_page", "pdf_lesson_page")),
                        (2, 2, 9, "print_textbook_index_position", 34, 228, 232, 26),
                    )
                    self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=228", entry["sources"])
                    self.assertIn("https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=26", entry["sources"])
                    self.assertIn("https://library.ksaa.gov.sa/links/epubs/alttawor_book.pdf#page=332", entry["sources"])
                elif entry["id"] == "ind_noun_transport_20261026_055":
                    ref, = entry["book_references"]
                    self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                            "printed_glossary_position", "pdf_glossary_page",
                                                            "printed_lesson_page", "pdf_lesson_page")),
                                     (2, 2, 9, "print_textbook_index_position", 42, 228, 237, 31))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عجل", entry["sources"])
                elif entry["id"] == "ind_noun_community_20261026_037":
                    ref, = entry["book_references"]
                    self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                            "printed_glossary_position", "pdf_glossary_page",
                                                            "printed_lesson_page", "pdf_lesson_page")),
                                     (2, 2, 9, "print_textbook_index_position", 48, 228, 245, 39))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/فقر", entry["sources"])
                elif entry["id"] == "ind_noun_transport_20261026_003":
                    ref, = entry["book_references"]
                    self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                            "printed_glossary_position", "pdf_glossary_page",
                                                            "printed_lesson_page", "pdf_lesson_page")),
                                     (2, 2, 9, "print_textbook_index_position", 60, 228, 237, 31))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ركب", entry["sources"])
                elif entry["id"] == "ind_noun_health_20261025_135":
                    self.assertEqual(lemma, "نَوْمٌ")
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نوم"])
                    self.assertEqual(entry["source_provenance"]["printed_page"], 364)
                    self.assertEqual(entry["source_provenance"]["cross_reference"], "نَامَ")
                elif entry["id"] == "ind_noun_environment_20261026_090":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 10))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]), (55, 228, 267, 61))
                    self.assertEqual(ref["printed_headword"], "نَوْعانِ")
                elif entry["id"] == "ind_noun_education_20261025_089":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]), (47, 228, 293, 87))
                    self.assertEqual(ref["printed_headword"], "عَمُود")
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عمد", entry["sources"])
                elif entry["id"] == "ind_noun_environment_20261026_041":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 13))
                    self.assertEqual((ref["printed_glossary_position"], ref["printed_glossary_page"],
                                      ref["pdf_glossary_page"], ref["printed_lesson_page"],
                                      ref["pdf_lesson_page"]), (17, 435, 229, 333, 127))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=127",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خلج",
                    ])
                elif entry["id"] in {'ind_noun_commerce_20261026_049'}:
                    expected = {'ind_noun_commerce_20261026_049': (27, 'عمل')}
                    pos, root = expected[entry["id"]]
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 13))
                    self.assertEqual((ref["printed_glossary_position"], ref["printed_glossary_page"],
                                      ref["pdf_glossary_page"], ref["printed_lesson_page"],
                                      ref["pdf_lesson_page"]), (pos, 435, 229, 341, 135))
                    sources = [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=135",
                    ]
                    if root:
                        sources.append("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root)
                    self.assertEqual(entry["sources"], sources)
                elif entry["id"] in {"ind_noun_health_20261025_056", "ind_noun_health_20261025_058"}:
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (2, 2, 15, "print_textbook_index_position"))
                    is_lung = entry["id"].endswith("_056")
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                      ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                     ("رِئَة", 28, 435, 229) if is_lung else ("شِرْيان", 33, 435, 229))
                    if is_lung:
                        self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (381, 175))
                        self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/الرئة", entry["sources"])
                    else:
                        self.assertNotIn("pdf_lesson_page", ref)
                        self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-217/aorta-in-arabic",
                                      entry["sources"])
                elif entry["id"] == "ind_noun_community_20261026_020":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (2, 2, 15, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_glossary_position"], ref["printed_glossary_page"],
                                      ref["pdf_glossary_page"], ref["printed_lesson_page"],
                                      ref["pdf_lesson_page"]), (43, 435, 229, 389, 183))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/حفظ",
                                  entry["sources"])
                    self.assertIn("وَحْدَةٌ", entry["meaning_ar"])
                    self.assertTrue(entry["additional_meanings_ar"])
                elif entry["id"] == "ind_noun_environment_20261026_072":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (3, 1, 1))
                    self.assertEqual((textbook_position(ref), ref["printed_headword"]), (35, "مَنْجَمٌ"))
                    self.assertNotIn("pdf_lesson_page", ref)
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/نجم", entry["sources"])
                elif entry["id"] == "ind_noun_transport_20261026_078":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 16))
                    self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]), (46, 407, 201))
                    self.assertEqual(ref["printed_headword"], "مَحَطَّات وُقُود")
                    self.assertEqual(lemma, "مَحَطَّةُ وَقُودٍ")
                elif entry["id"] == "ind_noun_transport_20261026_079":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (2, 2, 16, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                     (31, 229, 403, 197))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/شحن",
                                  entry["sources"])
                elif entry["id"] == "ind_noun_environment_20261026_131":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (2, 2, 16, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                     (36, 229, 411, 205))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/شمس",
                                  entry["sources"])
                elif entry["id"] == "ind_noun_commerce_20261026_116":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (3, 1, 3, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                      ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                     ("تَوْزِيعٌ", 19, 173, 200, 43, 69))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/وزع", entry["sources"])
                elif entry["id"] == "ind_noun_community_20261026_089":
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=115",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قلد",
                    ])
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (3, 1, 5, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                      ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                     ("تَقْلِيدٌ", 13, 174, 201, 89, 115))
                elif entry["id"] == "ind_noun_education_20261025_046":
                    ref, u14 = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 5, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                     ("مَفَاهِيمُ", 35, 174, 201))
                    self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (None, None))
                    self.assertEqual((u14["book"], u14["part"], u14["chapter"], textbook_position(u14),
                                      u14["printed_lesson_page"], u14["pdf_lesson_page"]),
                                     (4, 2, 14, 30, 355, 139))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/فهم",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=139",
                        "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/فهم",
                    ])
                elif entry["id"] == "ind_noun_community_20261026_106":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 6, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                     ("حُرِّيَّةٌ", 22, 174, 201))
                    self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (109, 135))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=135",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرر",
                    ])
                elif entry["id"] == "ind_noun_environment_20261026_002":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (3, 1, 7, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"],
                                      ref["pdf_glossary_page"], ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                     ("طَبِيعَةٌ", 24, 174, 201, 129, 155))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=155",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طبع",
                    ])
                elif entry["id"] == "ind_noun_community_20261026_205":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (3, 1, 8, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"],
                                      ref["pdf_glossary_page"], ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                     ("حُفْرَةٌ", 23, 174, 201, 149, 175))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=175",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حفر",
                    ])
                elif entry["id"] == "ind_noun_environment_20261026_010":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"],
                                      ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                     (3, 1, 8, 28, 174, 201, 149, 175))
                    self.assertEqual(entry["sources"][:3], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=175",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سحب",
                    ])
                elif entry["id"] == "ind_noun_environment_20261026_112":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (3, 2, 10, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"],
                                      ref["pdf_glossary_page"]), ("بُسْتَانٌ", 13, 384, 200))
                    self.assertNotIn("pdf_lesson_page", ref)
                    self.assertEqual(entry["sources"], [
                        "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/بستان-ما-معني",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بستان",
                    ])
                elif entry["id"] == "ind_noun_health_20261025_076":
                    ref, = entry["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                     (3, 2, 10, "print_textbook_index_position"))
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                      ref["pdf_glossary_page"], ref["pdf_lesson_page"]), ("كَبِدٌ", 41, 200, 42))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=42",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كبد",
                        "https://www.arabicacademy.gov.eg/ar/محرك-البحث/الكَبِدُ?exact_search=true",
                        "https://sunnah.com/bukhari:2363",
                        "https://www.ncbi.nlm.nih.gov/books/NBK500014/",
                    ])
                elif entry["id"] == "ind_noun_community_20261026_197":
                    ref, = entry["book_references"]
                    self.assertEqual(tuple(ref[k] for k in (
                        "book", "part", "chapter", "source_type",
                        "printed_glossary_position", "pdf_glossary_page", "pdf_lesson_page",
                    )), (4, 1, 1, "print_textbook_index_position", 41, 218, 21))
                    self.assertEqual(entry["sources"], [
                        "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=218",
                        "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=21",
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شيخ",
                    ])
                else:
                    if entry["id"] == "ind_noun_environment_20261026_060":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         (4, 1, 7, 22, 147, 165))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=165",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قمم",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_128":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         (4, 1, 8, 4, 169, 187))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=187",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رشد",
                        ])
                    elif entry["id"] == "ind_noun_technology_20261026_054":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         (4, 1, 8, 14, 169, 187))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/البرنامج",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=187",
                            "https://www.arabicacademy.gov.eg/ar/محرك-البحث/البرنامج+|+البرنامج",
                        ])
                    elif entry["id"] == "ind_noun_transport_20261026_046":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         (4, 1, 8, 8, 169, 187))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=187",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صلح",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_150":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         (4, 2, 13, 38, 333, 117))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=117",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبع",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صبب",
                            "https://sina.birzeit.edu/qabas/lemma/2022179600",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_117":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         (4, 2, 15, 26, 377, 161))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=161",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بيد",
                        ])
                    elif entry["id"] == "ind_noun_health_20261025_123":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         (4, 2, 16, 6, 399, 183))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شعع",
                        ])
                    elif entry["id"] == "ind_noun_health_20261025_030":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]), (4, 2, 16, 24, 399, 183))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرق",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_055":
                        ref, = entry["book_references"]
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]), (4, 2, 16, 36, 399, 183))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شلل",
                            "https://www.canada.ca/en/environment-climate-change/corporate/international-affairs/partnerships-countries-regions/north-america/canada-united-states-niagara-river-treaty.html",
                        ])
                    elif entry["id"] in {"ind_noun_environment_20261026_070", "ind_noun_transport_20261026_116"}:
                        ref, = entry["book_references"]
                        rock = entry["id"] == "ind_noun_environment_20261026_070"
                        self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                          ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                         (4, 2, 16, 37 if rock else 39, 399, 183))
                        self.assertEqual(entry["sources"], [
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                            "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + ("صخر" if rock else "قطر"),
                            *([
                                "https://arabiclexicon.hawramani.com/صَخَرَ/?book=9",
                                "https://quran.ksu.edu.sa/tafseer/saadi/sura18-aya63.html",
                            ] if rock else []),
                        ])
                    elif entry["id"] == "ind_noun_transport_20261026_095":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 65)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بحر",
                            "https://www.arabicacademy.gov.eg/ar/محرك-البحث/البحار",
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_141":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 66)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بدل",
                            "https://www.arabicacademy.gov.eg/ar/محرك-البحث/البدل",
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_063":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 67)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بدل",
                            "https://www.arabicacademy.gov.eg/ar/محرك-البحث/البديل",
                        ])
                    elif entry["id"] == "ind_noun_transport_20261026_082":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 69)
                        self.assertEqual(entry["sources"], ["https://almougem.com/search.php?mdatabase=lmougem&query=بضاعة"])
                    elif entry["id"] == "ind_noun_community_20261026_164":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 72)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بلغ",
                            "https://tafsir.app/lisan/بلغ",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura5-aya99.html",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_066":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 95)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وقع",
                            "https://www.habous.gov.ma/daouat-alhaq/item/7107",
                        ])
                    elif entry["id"] == "ind_noun_commerce_20261026_030":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 78)
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خفض"])
                    elif entry["id"] == "ind_noun_environment_20261026_096":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 87)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كثر",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura102-aya1.html",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_015":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 99)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جور",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura4-aya36.html",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_059":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 101)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جبل",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura59-aya21.html",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_123":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 101)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جحر",
                            "https://dorar.net/h/ncqNgTAH/osoul",
                            "https://sunnah.com/bukhari:3456",
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_088":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 102)
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جدول"])
                    elif entry["id"] == "ind_noun_health_20261025_018":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 103)
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/جرع'])
                    elif entry["id"] == "ind_noun_health_20261025_028":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 103)
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/جرح', 'https://quran.ksu.edu.sa/tafseer/tabary/sura5-aya45.html', 'https://khzanah.com/books/5530/text/ar/13', 'https://khzanah.com/books/12/text/ar/7'])
                    elif entry["id"] == "ind_noun_health_20261025_090":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 103)
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/جرثم'])
                    elif entry["id"] == "ind_noun_health_20261025_095":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 103)
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/جرح', 'https://sunnah.com/bukhari:4075'])
                    elif entry["id"] == "ind_noun_environment_20261026_043":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 104)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جزر",
                            "https://www.ga.gov.au/scientific-topics/national-location-information/geography",
                        ])
                    elif entry["id"] == "ind_noun_transport_20261026_036":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 104)
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جسر"])
                    elif entry["id"] == "ind_noun_health_20261025_048":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (105, 109))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جفف"])
                    elif entry["id"] == "ind_noun_health_20261025_069":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (106, 110))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمجم"])
                    elif entry["id"] == "ind_noun_commerce_20261026_026":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (107, 111))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمهر"])
                    elif entry["id"] == "ind_noun_community_20261026_004":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (107, 111))
                        self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/جنس", entry["sources"])
                        self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/الجنسية", entry["sources"])
                        self.assertEqual(entry["example_evidence"][-1], "printed_source_example")
                    elif entry["id"] == "ind_noun_community_20261026_025":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (106, 110))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمع"])
                    elif entry["id"] == "ind_noun_commerce_20261026_134":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (106, 110))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمرك", "https://gstc.gov.sa/ar/Help/FAQs/Pages/FAQ_016.aspx"])
                    elif entry["id"] == "ind_noun_transport_20261026_072":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (110, 114))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حدث"])
                    elif entry["id"] in {
                        "ind_noun_education_20261025_036", "ind_noun_technology_20261026_001", "ind_noun_transport_20261026_004",
                    }:
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (111, 115))
                        expected_root = {
                            "ind_noun_education_20261025_036": "حشي",
                            "ind_noun_technology_20261026_001": "حسب",
                            "ind_noun_transport_20261026_004": "حفل",
                        }[entry["id"]]
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + expected_root])
                    elif entry["id"] == "ind_noun_environment_20261026_084":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (112, 116))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حوي"])
                    elif entry["id"] == "ind_noun_education_20261025_120":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["continuation_printed_page"], p["continuation_pdf_page"]), (115, 119, 116, 120))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرف",
                            "https://quran.com/22/11",
                            "https://sunnah.com/bukhari:4992",
                            "https://sunnah.com/ibnabishayba/23",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_023":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (115, 119))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرر"])
                    elif entry["id"] == "ind_noun_community_20261026_043":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (116, 120))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرف'])
                    elif entry["id"] == "ind_noun_education_20261025_122":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (116, 120))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرك'])
                    elif entry["id"] == "ind_noun_environment_20261026_118":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (118, 122))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حشر",
                            "https://animals.sandiegozoo.org/animals/scorpion",
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_010":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (119, 123))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حصص'])
                    elif entry["id"] == "ind_noun_environment_20261026_069":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (119, 123))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/حصى', 'https://sunnah.com/muslim:857a'])
                    elif entry["id"] == "ind_noun_health_20261025_024":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (121, 125))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حقن'])
                    elif entry["id"] == "ind_noun_commerce_20261026_077":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (121, 125))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حقق', 'https://quran.com/51/23', 'https://quran.com/17/81', 'https://sunnah.com/bukhari:3435'])
                    elif entry["id"] == "ind_noun_health_20261025_038":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (124, 128))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمم', 'https://www.islamarchive.cc/maagem?search=حميا'])
                    elif entry["id"] == "ind_noun_health_20261025_070":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (125, 129))
                        self.assertEqual(entry["sources"], ['https://www.almougem.com/search.php?query=الحنجرة', 'https://tafsir.net/uploads/books/812/6670.pdf#page=36', 'https://quran.com/33/10'])
                    elif entry["id"] == "ind_noun_community_20261026_016":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (125, 129))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حيي', 'https://quran.com/21/30', 'https://almougem.com/search.php?mdatabase=lmougem&query=حيي'])
                    elif entry["id"] == "ind_noun_community_20261026_094":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (125, 129))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حور'])
                    elif entry["id"] == "ind_noun_education_20261025_034":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (128, 132))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ختم", "https://quran.com/114"])
                    elif entry["id"] == "ind_noun_technology_20261026_037":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (128, 132))
                        self.assertEqual(entry["source_provenance"]["evidence_scope"], "printed_person_sense_only_preserving_prior_computing_sense")
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خدم"])
                    elif entry["id"] == "ind_noun_education_20261025_135":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (130, 134))
                        self.assertEqual(entry["source_provenance"]["evidence_scope"], "printed_news_and_condition_senses_not_grammatical_usage")
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خبر",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura9-aya94.html",
                        ])
                    elif entry["id"] == "ind_noun_commerce_20261026_013":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (130, 134))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خدم"])
                    elif entry["id"] == "ind_noun_commerce_20261026_041":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (131, 135))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خسر"])
                    elif entry["id"] == "ind_noun_education_20261025_064":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (133, 137))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خطأ",
                            "https://quran.com/4/92",
                            "https://tafsir.app/lisan/خطأ",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_097":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (135, 139))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خلف",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura17-aya76.html",
                        ])
                    elif entry["id"] == "ind_noun_health_20261025_082":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (136, 140))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خلو",
                            "https://up.4read.net/zahef/books/1653671647.pdf#page=586",
                            "https://wiki.dorar-aliraq.net/lisan-alarab/خلا",
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_062":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (137, 141))
                        self.assertEqual(entry["sources"], [
                            'https://www.arabicacademy.gov.eg/ar/search_engine/roots/خير',
                            'https://quran.com/38/47',
                            'https://dorar.net/h/d86WEh52/osoul',
                            'https://dorar.net/h/AOvgDMXk/osoul',
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_069":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (139, 143))
                        self.assertEqual(entry["sources"], [
                            "https://library.ksaa.gov.sa/links/epubs/alttawor_book.pdf#page=377",
                        ])
                    elif entry["id"] == "ind_noun_transport_20261026_119":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (140, 144))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/درج",
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_054":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (141, 145))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/درج",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura2-aya228.html",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_170":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (142, 146))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دعو"])
                    elif entry["id"] == "ind_noun_community_20261026_174":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (143, 147))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دلل",
                            "https://quran.com/25/45",
                            "https://almougem.com/search.php?mdatabase=lmougem&query=%D8%AF%D9%84",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_125":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"]), (144, 148))
                        self.assertEqual(provenance["continuation_printed_page"], 145)
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دور"])
                    elif entry["id"] == "ind_noun_commerce_20261026_062":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (145, 149, "left"))
                        self.assertEqual(provenance["quran_reference"], "2:282")
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دين",
                            "https://quran.com/2/282",
                        ])
                    elif entry["id"] == "ind_noun_transport_20261026_077":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"]), (145, 149))
                        self.assertEqual(entry["sources"], ["https://www.eia.gov/tools/glossary/index.php?id=Diesel+fuel"])
                    elif entry["id"] == "ind_noun_transport_20261026_031":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (150, 154, "left"))
                        self.assertEqual(provenance["quran_reference"], "22:27")
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رجل",
                            "https://quran.com/22/27",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura22-aya27.html",
                            "https://islamweb.net/ar/library/content/122/3066/رجل",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_018":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (154, 158, "left"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رذذ",
                            "https://www.islamweb.net/ar/library/content/122/3106/رذذ",
                        ])
                    elif entry["id"] == "ind_noun_transport_20261026_015":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (156, 160))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/رصف', 'https://www.islamarchive.cc/maagem?search=رصف'])
                    elif entry["id"] == "ind_noun_commerce_20261026_061":
                        self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (156, 160))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/رصد'])
                    elif entry["id"] == "ind_noun_environment_20261026_025":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_plural"]), (157, 161, "رُعُودٌ"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رعد",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura2-aya19.html",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_068":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_plurals"]), (161, 165, ["رِمَالٌ"]))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/رمل"])
                    elif entry["id"] == "ind_noun_health_20261025_054":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (166, 170, "11:106; 25:12"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زفر",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura11-aya106.html",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura25-aya12.html",
                            "https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_075":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (167, 171, "99:1; 33:11"))
                        self.assertEqual(entry["sources"], [
                            'https://www.arabicacademy.gov.eg/ar/search_engine/roots/زلزل',
                            'https://quran.com/az-zalzalah/1',
                            'https://quran.com/al-ahzab/11',
                            'https://www.usgs.gov/programs/earthquake-hazards/science-earthquakes',
                            'https://islamweb.net/ar/library/content/122/3553/زلل',
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_104":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (168, 172, "20:131"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زهر",
                            "https://quran.com/ta-ha/131",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura20-aya131.html",
                            "https://www.islamweb.net/ar/library/content/69/338/سورة-طه",
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_060":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["cross_reference"]), (170, 174, "سَأَلَ"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سأل"])
                    elif lemma == "سَائِقٌ":
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سوق"])
                    elif entry["id"] == "ind_noun_environment_20261026_045":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 171)
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سحل",
                                                           "https://quran.ksu.edu.sa/tafseer/tabary/sura20-aya39.html"])
                    elif entry["id"] == "ind_noun_education_20261025_042":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (259, 264, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فقر'])
                    elif entry["id"] == "ind_noun_education_20261025_043":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (177, 181, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سطر"])
                    elif entry["id"] == "ind_noun_education_20261025_126":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["cross_reference"]), (180, 184, "سَكَنَ"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سكن"])
                    elif entry["id"] == "ind_noun_environment_20261026_110":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (181, 185, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سمد"])
                    elif entry["id"] == "ind_noun_environment_20261026_058":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (183, 187, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سهل"])
                    elif entry["id"] == "ind_noun_environment_20261026_019":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (185, 189, "34:16"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سيل",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura34-aya16.html",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_138":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (186, 190, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/شيع"])
                    elif entry["id"] == "ind_noun_environment_20261026_114":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (188, 192, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/شتل"])
                    elif entry["id"] == "ind_noun_transport_20261026_125":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (190, 194, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/شرع"])
                    elif entry["id"] == "ind_noun_environment_20261026_014":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 203)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صقع",
                            "https://forecast.weather.gov/glossary.php?word=frost",
                        ])
                    elif entry["id"] == "ind_noun_commerce_20261026_100":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 203)
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/صفق"])
                    elif entry["id"] == "ind_noun_environment_20261026_012":
                        self.assertEqual(entry["source_provenance"]["printed_page"], 208)
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضبب",
                            "https://www.weather.gov/otx/full_weather_glossary",
                        ])
                    elif entry["id"] == "ind_noun_commerce_20261026_132":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"]), (209, 213))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضرب"])
                    elif entry["id"] in {"ind_noun_commerce_20261026_071", "ind_noun_education_20261025_124"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"]), (210, 214))
                        root = "ضمن" if entry["id"] == "ind_noun_commerce_20261026_071" else "ضمم"
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
                    elif entry["id"] == "ind_noun_education_20261025_153":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"]), (210, 214))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضمر"])
                    elif entry["id"] == "ind_noun_transport_20261026_098":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"]), (212, 216))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طير"])
                    elif entry["id"] == "ind_noun_environment_20261026_004":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                         (217, 221, "right"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طقس",
                            "https://www.mofradat.com/طقس",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_067":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["quran_reference"]),
                                         (220, 224, ["7:12", "38:76"]))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طين",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura7-aya12.html",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura38-aya76.html",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_030":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["quran_reference"]),
                                         (221, 225, "28:24"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ظلل",
                            "https://quran.com/28/24",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_008":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                         (224, 229, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عصف"])
                    elif entry["id"] == "ind_noun_education_20261025_100":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_sense_number"]),
                                         (226, 231, 2))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عمل"])
                    elif entry["id"] == "ind_noun_community_20261026_101":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"]), (229, 234))
                        self.assertEqual(source["cross_reference"], "عَدَلَ")
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدل"])
                    elif entry["id"] == "ind_noun_health_20261025_087":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                         (229, 234, "left"))
                        self.assertEqual(entry["example_evidence"][0], "printed_hadith_excerpt")
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدو",
                            "https://sunnah.com/bukhari:5757",
                            "https://sunnah.com/bukhari:5771",
                        ])
                    elif entry["id"] in {"ind_noun_environment_20261026_122", "ind_noun_environment_20261026_126"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                         (232, 237, "left"))
                        root = {"ind_noun_environment_20261026_122": "عشش", "ind_noun_environment_20261026_126": "عشب"}[entry["id"]]
                        sources = ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root]
                        if root == "عشب":
                            sources.append("https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/العشب")
                        self.assertEqual(entry["sources"], sources)
                    elif entry["id"] == "ind_noun_health_20261025_066":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                         (233, 238, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عصب"])
                    elif entry["id"] == "ind_noun_health_20261025_061":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                         (234, 239, "left"))
                        self.assertEqual(entry["example_evidence"][1], "printed_quran_excerpt")
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عظم",
                            "https://quran.com/6/146",
                        ])
                    elif entry["id"] in {"ind_noun_health_20261025_094", "ind_noun_education_20261025_097"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_segment"]),
                                         (236, 241, "right_top"))
                        roots = {"ind_noun_health_20261025_094": "علج", "ind_noun_education_20261025_097": "علق"}
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + roots[entry["id"]]])
                    elif entry["id"] == "ind_noun_health_20261025_103":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_segment"]),
                                         (236, 241, "right_tail"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/علم"])
                    elif entry["id"] in {"ind_noun_education_20261025_089", "ind_noun_commerce_20261026_009", "ind_noun_commerce_20261026_049"}:
                        source = entry["source_provenance"]
                        expected = {
                            "ind_noun_education_20261025_089": ("right", "عمد"),
                            "ind_noun_commerce_20261026_009": ("left", "عمل"),
                            "ind_noun_commerce_20261026_049": ("right", "عمل"),
                        }
                        col, root = expected[entry["id"]]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                         (238, 243, col))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
                    elif entry["id"] == "ind_noun_education_20261025_044":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                         (239, 244, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عنون"])
                    elif entry["id"] == "ind_noun_environment_20261026_119":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (255, 260, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرش', 'https://quran.com/101/4'])
                    elif entry["id"] == "ind_noun_commerce_20261026_058":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (251, 256, "left"))
                        self.assertEqual(entry["sources"], ['https://thahabi.org/book/9275/read/141'])
                    elif entry["id"] == "ind_noun_commerce_20261026_108":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (251, 256, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فأي', 'https://quran.com/2/249', 'https://islamweb.net/ar/library/content/122/6078/فأي'])
                    elif entry["id"] == "ind_noun_health_20261025_133":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (250, 255, "right"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/غيب",
                            "https://my.clevelandclinic.org/health/diseases/6007-coma-persistent-vegetative-state",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_127":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]),
                                         (242, 247, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غيب"])
                    elif entry["id"] in {"ind_noun_health_20261025_044", "ind_noun_health_20261025_080"}:
                        p = entry["source_provenance"]
                        expected = {"ind_noun_health_20261025_044": ("right", "غثو"),
                                    "ind_noun_health_20261025_080": ("left", "غدد")}
                        column, root = expected[entry["id"]]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (244, 249, column))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
                    elif entry["id"] == "ind_noun_environment_20261026_029":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (246, 251, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غرب",
                                                            "https://quran.com/20/130"])
                    elif entry["id"] == "ind_noun_environment_20261026_102":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (247, 252, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غصن"])
                    elif entry["id"] == "ind_noun_environment_20261026_020":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (262, 267, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فيض",
                                                            "https://www.islamweb.net/ar/library/content/122/6426/فيض"])
                    elif entry["id"] == "ind_noun_technology_20261026_061":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (263, 268, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قوم"])
                    elif entry["id"] == "ind_noun_environment_20261026_037":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (264, 269, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرر', 'https://education.nationalgeographic.org/resource/Continent/'])
                    elif entry["id"] == "ind_noun_transport_20261026_091":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (264, 269, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرب'])
                    elif entry["id"] == "ind_noun_community_20261026_168":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (264, 269, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قضي', 'https://sunnah.com/bukhari:7158'])
                    elif entry["id"] == "ind_noun_education_20261025_050":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (265, 270, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قعد', 'https://quran.com/2/127'])
                    elif entry["id"] == "ind_noun_community_20261026_055":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (265, 270, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قنن'])
                    elif entry["id"] == "ind_noun_community_20261026_013":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (268, 273, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرب'])
                    elif entry["id"] == "ind_noun_community_20261026_119":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (268, 273, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرر', 'https://quran.com/23/13'])
                    elif entry["id"] == "ind_noun_health_20261025_020":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (269, 274, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرص"])
                    elif entry["id"] == "ind_noun_commerce_20261026_063":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (269, 274, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرض", "https://quran.com/5/12"])
                    elif entry["id"] == "ind_noun_commerce_20261026_064":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (270, 275, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قسط'])
                    elif entry["id"] == "ind_noun_community_20261026_018":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (270, 275, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قري', 'https://quran.com/4/75'])
                    elif entry["id"] == "ind_noun_transport_20261026_113":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (272, 277, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قطر'])
                    elif entry["id"] == "ind_noun_community_20261026_177":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (272, 277, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قضي'])
                    elif entry["id"] in {"ind_noun_health_20261025_023", "ind_noun_environment_20261026_124"}:
                        p = entry["source_provenance"]
                        root, column = ("قطر", "right") if entry["id"] == "ind_noun_health_20261025_023" else ("قطع", "left")
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (273, 278, column))
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
                    elif entry["id"] == "ind_noun_health_20261025_057":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (274, 279, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قلب', 'https://quran.com/26/89'])
                    elif entry["id"] == "ind_noun_health_20261025_118":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (277, 282, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قيس"])
                    elif entry["id"] == "ind_noun_community_20261026_105":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (282, 287, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كرم"])
                    elif entry["id"] == "ind_noun_environment_20261026_032":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (284, 289, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كسف', 'https://science.nasa.gov/eclipses/'])
                    elif entry["id"] in {"ind_noun_education_20261025_116", "ind_noun_commerce_20261026_072"}:
                        p = entry["source_provenance"]
                        root = "كفأ" if entry["id"].endswith("_116") else "كفل"
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (285, 290, "right"))
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
                    elif entry["id"] == "ind_noun_health_20261025_077":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (286, 291, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كلي', 'https://www.arabicacademy.gov.eg/ar/محرك-البحث/الكُلْيَةُ', 'https://www.niddk.nih.gov/health-information/kidney-disease/kidneys-how-they-work'])
                    elif entry["id"] == "ind_noun_environment_20261026_033":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (288, 293, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كوكب', 'https://quran.com/24/35', 'https://science.nasa.gov/solar-system/planets/what-is-a-planet/'])
                    elif entry["id"] == "ind_noun_community_20261026_056":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_continuation_column"]), (289, 294, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لوح"])
                    elif entry["id"] == "ind_noun_transport_20261026_029":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (290, 295, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لفت"])
                    elif entry["id"] == "ind_noun_education_20261025_076":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (291, 296, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لجن"])
                    elif entry["id"] == "ind_noun_community_20261026_092":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (295, 298, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لهج"])
                    elif entry["id"] == "ind_noun_community_20261026_024":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (297, 300, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/أسس"])
                    elif entry["id"] == "ind_noun_education_20261025_134":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (301, 304, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/بدأ",
                                                            "https://islamcontent.com/storage/contents/203/ar-sharah-alajarumia.pdf#page=89"])
                    elif entry["id"] in {"ind_noun_health_20261025_115", "ind_noun_community_20261026_082"}:
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (302, 305, "right"))
                        root = "تبع" if entry["id"] == "ind_noun_health_20261025_115" else "تحف"
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
                    elif entry["id"] == "ind_noun_community_20261026_208":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]),
                                         (304, 307, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نزه",
                                                            "https://sina.birzeit.edu/qabas/lemma/2022216500"])
                    elif entry["id"] == "ind_noun_education_20261025_048":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (304, 307, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/مثل'])
                    elif entry["id"] == "ind_noun_community_20261026_001":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (305, 308, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جمع"])
                    elif entry["id"] == "ind_noun_community_20261026_115":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (306, 309, "right_top"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جلس"])
                    elif entry["id"] == "ind_noun_community_20261026_131":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (306, 309, "right_top"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جلل"])
                    elif entry["id"] == "ind_noun_education_20261025_011":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (306, 309, "left_top"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حضر'])
                    elif entry["id"] == "ind_noun_community_20261026_020":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (306, 309, "left_top"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حفظ'])
                    elif entry["id"] == "ind_noun_community_20261026_167":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (306, 309, "left_tail"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمي', 'https://www.arabicacademy.gov.eg/ar/items/اسم_الفاعل_في_مثل_المحامي_والطالب_والراعي_أو_عَمَلُ_اسم_الفاعل'])
                    elif entry["id"] == "ind_noun_community_20261026_036":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (307, 310, "right_top"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حوج'])
                    elif entry["id"] == "ind_noun_transport_20261026_049":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["continuation_column"]), (307, 310, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرك"])
                    elif entry["id"] == "ind_noun_environment_20261026_107":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (307, 310, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حصل'])
                    elif entry["id"] == "ind_noun_transport_20261026_014":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (307, 310, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حطط'])
                    elif entry["id"] == "ind_noun_commerce_20261026_004":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (308, 311, "right_top"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حلل'])
                    elif entry["id"] == "ind_noun_environment_20261026_039":
                        self.assertEqual(entry["source_provenance"]["print_segment"], "right_tail")
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حوط'])
                    elif entry["id"] == "ind_noun_health_20261025_068":
                        self.assertEqual(entry["source_provenance"]["print_segment"], "left")
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/مخخ', 'https://khzanah.com/books/7517/text/ar/54'])
                    elif entry["id"] == "ind_noun_health_20261025_003":
                        self.assertEqual(entry["source_provenance"]["print_segment"], "left")
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/خبر'])
                    elif entry["id"] == "ind_noun_community_20261026_218":
                        self.assertEqual(entry["source_provenance"]["print_segment"], "left")
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/خلف'])
                    elif entry["id"] == "ind_noun_education_20261025_119":
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (309, 312, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/خرج'])
                    elif entry["id"] in {"ind_noun_community_20261026_019", "ind_noun_commerce_20261026_094"}:
                        provenance = entry["source_provenance"]
                        self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]),
                                         (311, 314, "left"))
                        root = "مدن" if entry["id"] == "ind_noun_community_20261026_019" else "دور"
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
                    elif entry["id"] == "ind_noun_community_20261026_132":
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ذيع"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 312)
                    elif entry["id"] in {"ind_noun_health_20261025_116", "ind_noun_education_20261025_066", "ind_noun_community_20261026_195"}:
                        roots = {
                            "ind_noun_health_20261025_116": "رجع",
                            "ind_noun_education_20261025_066": "رقب",
                            "ind_noun_community_20261026_195": "رهق",
                        }
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{roots[entry['id']]}"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 312)
                    elif entry["id"] in {"ind_noun_education_20261025_003", "ind_noun_health_20261025_104"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (313, 316, "left"))
                        roots = ["رحل"] if entry["id"] == "ind_noun_education_20261025_003" else ["مرض", "علل", "صحح"]
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}" for root in roots])
                    elif entry["id"] == "ind_noun_environment_20261026_125":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["quran_reference"]), (314, 317, "87:4"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رعي",
                            "https://quran.com/87/4",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كلأ",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رتع",
                        ])
                    elif entry["id"] in ('ind_noun_community_20261026_052', 'ind_noun_commerce_20261026_148'):
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (316, 319, "left"))
                        roots = {'ind_noun_community_20261026_052': ['سأل'], 'ind_noun_commerce_20261026_148': ['مسح']}
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}" for root in roots[entry['id']]])
                    elif entry["id"] in ('ind_noun_community_20261026_032', 'ind_noun_community_20261026_102', 'ind_noun_transport_20261026_132', 'ind_noun_transport_20261026_009'):
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (316, 319, "left"))
                        roots = {'ind_noun_community_20261026_032': ['سعد', 'عون', 'عرقل'], 'ind_noun_community_20261026_102': ['سوي', 'مثل', 'عدل', 'فوت'], 'ind_noun_transport_20261026_132': ['سوف'], 'ind_noun_transport_20261026_009': ['سفر', 'قوم', 'رحل']}
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}" for root in roots[entry['id']]])
                    elif entry["id"] in {"ind_noun_commerce_20261026_078", "ind_noun_environment_20261026_147"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (318, 321, "right"))
                        roots = ["هلك", "نتج"] if entry["id"].endswith("_078") else ["نقع"]
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}" for root in roots])
                    elif entry["id"] == "ind_noun_education_20261025_021":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (321, 324, "left"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صدر",
                            "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/المصدر",
                        ])
                    elif entry["id"] in {"ind_noun_education_20261025_045", "ind_noun_commerce_20261026_038", "ind_noun_commerce_20261026_052"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (322, 325, "right"))
                        root = "صلح" if entry["id"].endswith("_045") else "صرف"
                        links = [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"]
                        if entry["id"].endswith("_052"):
                            links.extend([
                                "https://almougem.com/search.php?mdatabase=lmougem&query=صرف",
                                "https://www.arabicacademy.gov.eg/ar/محرك-البحث/المَصْرَفُ?exact_search=true",
                            ])
                        self.assertEqual(entry["sources"], links)
                    elif entry["id"] in {"ind_noun_transport_20261026_097", "ind_noun_transport_20261026_122"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (323, 326, "left"))
                        if entry["id"].endswith("_122"):
                            self.assertEqual(lemma, "مِضْمَارٌ")
                            sources = ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضمر",
                                       "https://lisan.digital/ar/kok/ضمر/sozluk/lisan"]
                        else:
                            sources = ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طير"]
                        self.assertEqual(entry["sources"], sources)
                    elif entry["id"] in {"ind_noun_transport_20261026_126", "ind_noun_health_20261025_117"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (335, 338, "left"))
                        root = {"ind_noun_transport_20261026_126": "ملح", "ind_noun_health_20261025_117": "لحظ"}[entry["id"]]
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
                    elif entry["id"] == "ind_noun_education_20261025_019":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (336, 339, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لخص"])
                    elif entry["id"] in {"ind_noun_technology_20261026_045", "ind_noun_community_20261026_079"}:
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (336, 339, "left"))
                        if entry["id"] == "ind_noun_technology_20261026_045":
                            self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لفف", "https://www.bookleaks.com/files/fhrst7/106.pdf#page=166"])
                        else:
                            self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لعب"])
                    elif entry["id"] == "ind_noun_health_20261025_009":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (338, 341, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرض"])
                    elif entry["id"] == "ind_noun_environment_20261026_003":
                        source = entry["source_provenance"]
                        self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (339, 342, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نوخ", "https://wmo.int/ar/almwdwat/almnakh"])
                    elif entry["id"] == "ind_noun_community_20261026_086":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (339, 342, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نسب"])
                    elif entry["id"] == "ind_noun_environment_20261026_017":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (324, 327, "right"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مطر",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/غيث",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura26-aya173.html",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura27-aya58.html",
                            "https://mc.dlib.nyu.edu/files/books/princeton_aco000112/princeton_aco000112_hi.pdf#page=121",
                            "https://khzanah.com/books/86/text/ar/204",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_186":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["example_continuation_column"]), (325, 328, "left"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عيش",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura78-aya11.html",
                        ])
                    elif entry["id"] == "ind_noun_education_20261025_158":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["example_continuation_column"]), (326, 329, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عجم"])
                    elif entry["id"] == "ind_noun_health_20261025_074":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (326, 329, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/معد', 'https://ibnalqayim.net/read/zad-al-maad/2420', 'https://www.islamweb.net/ar/fatwa/7372/'])
                    elif entry["id"] == "ind_noun_health_20261025_144":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (326, 329, "left"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدن'])
                    elif entry["id"] == "ind_noun_community_20261026_083":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (327, 330, "right"))
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/عرض'])
                    elif entry["id"] in {"ind_noun_education_20261025_052", "ind_noun_education_20261025_165"}:
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (328, 331, "right"))
                        root = "عير" if entry["id"].endswith("_052") else "عني"
                        self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
                    elif entry["id"] == "ind_noun_health_20261025_062":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_headword"]), (330, 333, "مِفْصَلٌ"))
                        self.assertEqual(entry["arabic"], "مَفْصِلٌ")
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/فصل",
                            "https://lib.rafed.net/view.php?b_id=3078&page=104&type=c_fbook",
                            "https://islamweb.net/ar/library/content/122/6259/فصل",
                        ])
                    elif entry["id"] == "ind_noun_commerce_20261026_151":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (330, 333, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قول"])
                    elif entry["id"] == "ind_noun_education_20261025_007":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (331, 334, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرر"])
                    elif entry["id"] == "ind_noun_education_20261025_033":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (331, 334, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدم"])
                    elif entry["id"] == "ind_noun_education_20261025_053":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (332, 335, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قيس"])
                    elif entry["id"] == "ind_noun_community_20261026_003":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (332, 335, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قوم", "https://quran.com/9/21", "https://quran.com/14/40"])
                    elif entry["id"] in {"ind_noun_health_20261025_086", "ind_noun_commerce_20261026_103", "ind_noun_education_20261025_075"}:
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (339, 342, "left"))
                        root, extra = {
                            "ind_noun_health_20261025_086": ("منع", ["https://www.who.int/ar/news-room/feature-stories/detail/how-do-vaccines-work"]),
                            "ind_noun_commerce_20261026_103": ("نفس", []),
                            "ind_noun_education_20261025_075": ("نقش", []),
                        }[entry["id"]]
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root, *extra])
                    elif entry["id"] == "ind_noun_education_20261025_012":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (354, 357, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ندو"])
                    elif entry["id"] == "ind_noun_community_20261026_014":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (355, 358, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نسب", "https://sunnah.com/muslim:2490"])
                    elif entry["id"] == "ind_noun_education_20261025_108":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"], p["cross_reference"]), (356, 359, "left", "نَشَرَ"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر"])
                    elif entry["id"] == "ind_noun_health_20261025_083":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (356, 359, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نسج", "https://un.uobasrah.edu.iq/lectures/5019.pdf#page=8", "https://openstax.org/books/anatomy-and-physiology/pages/1-2-structural-organization-of-the-human-body"])
                    elif entry["id"] == "ind_noun_community_20261026_098":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"], p["cross_reference"]), (354, 357, "right", "نَازَعَ"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نزع"])
                    elif entry["id"] == "ind_noun_education_20261025_131":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (341, 344, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نصب"])
                    elif entry["id"] == "ind_noun_technology_20261026_020":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (342, 345, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نفذ"])
                    elif entry["id"] == "ind_noun_education_20261025_115":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (342, 345, "left"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مهر",
                            "https://www.islamweb.net/ar/library/content/125/2936/%D9%85-%D9%87-%D8%B1",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_042":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مهن"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 344)
                    elif entry["id"] == "ind_noun_commerce_20261026_018":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وصف"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 344)
                    elif entry["id"] == "ind_noun_community_20261026_002":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وطن"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 344)
                    elif entry["id"] == "ind_noun_community_20261026_120":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وفق"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 345)
                    elif entry["id"] == "ind_noun_environment_20261026_047":
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/موج",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura10-aya22.html",
                            "https://science.nasa.gov/ems/02_anatomy/",
                        ])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 345)
                    elif entry["id"] == "ind_noun_environment_20261026_142":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وسم"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 345)
                    elif entry["id"] == "ind_noun_commerce_20261026_095":
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وظف"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 346)
                    elif entry["id"] == "ind_noun_health_20261025_113":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وعد",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura11-aya81.html",
                            "https://www.arabdict.com/ar/عربي-عربي/مَوْعِد",
                        ])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 346)
                    elif entry["id"] == "ind_noun_commerce_20261026_043":
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/وزن', 'https://www.mof.gov.sa/ar/financial-and-economic-dictionary'])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 347)
                    elif entry["id"] == "ind_noun_transport_20261026_088":
                        self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/وني', 'https://www.islamweb.com/ar/library/content/122/9198/وني', 'https://www.mofradat.com/1759/مِينَاء'])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 347)
                    elif entry["id"] == "ind_noun_education_20261025_027":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر"])
                        self.assertEqual(entry["source_provenance"]["printed_page"], 349)
                    elif entry["id"] == "ind_noun_health_20261025_051":
                        self.assertEqual(entry["book_references"], [])
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبض"])
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (351, 354, "left"))
                    elif entry["id"] == "ind_noun_health_20261025_015":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (352, 355, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نتج"])
                    elif entry["id"] == "ind_noun_environment_20261026_034":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (352, 355, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نجم", "https://quran.com/16/12", "https://science.nasa.gov/universe/stars/"])
                    elif entry["id"] == "ind_noun_environment_20261026_120":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (353, 356, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نحل", "https://quran.com/16/68"])
                    elif entry["id"] == "ind_noun_education_20261025_118":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (358, 361, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نطق"])
                    elif entry["id"] == "ind_noun_community_20261026_054":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (358, 361, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نظم"])
                    elif entry["id"] in {"ind_noun_community_20261026_045", "ind_noun_community_20261026_095"}:
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (360, 363, "left"))
                        root = "نقب" if entry["id"].endswith("_045") else "نقش"
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
                    elif entry["id"] == "ind_noun_commerce_20261026_048":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (360, 363, "left"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نقد"])
                    elif entry["id"] == "ind_noun_commerce_20261026_091":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (361, 364, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نقص"])
                    elif entry["id"] == "ind_noun_transport_20261026_001":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (361, 364, "right"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نقل"])
                    elif entry["id"] == "ind_noun_health_20261025_137":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (358, 361, "left"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نعس",
                            "https://lisan.digital/ar/kok/نعس/sozluk/tehzib",
                        ])
                    elif entry["id"] == "ind_noun_transport_20261026_105":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"], p["cross_reference"]), (366, 369, "left", "هَبَطَ"))
                        self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/هبط"])
                    elif entry["id"] == "ind_noun_education_20261025_035":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (366, 369, "right"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/همش",
                            "https://almougem.com/search.php?mdatabase=lmougem&query=هامش",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_051":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (363, 366, "left"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نهر",
                            "https://quran.com/18/33",
                            "https://quran.com/71/12",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_056":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (373, 376, "left"))
                        self.assertEqual(entry["sources"], [
                            "https://www.almougem.com/search.php?mdatabase=lmougem&query=وديان",
                            "https://quran.ksu.edu.sa/tafseer/katheer/sura14-aya37.html",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_065":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (373, 376, "right"))
                        self.assertEqual(entry["sources"], [
                            "https://www.almougem.com/search.php?query=واحة",
                        ])
                    elif entry["id"] == "ind_noun_community_20261026_070":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"], p["scan_copy"]), (382, 386, "left", "KTB_0126132"))
                        self.assertEqual(entry["sources"], [
                            "https://turath.io/book/1046984?page=386",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وكل",
                            "https://quran.com/ar/6%3A66/tafsirs/ar-tafsir-al-tabari",
                        ])
                    elif entry["id"] == "ind_noun_health_20261025_064":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (375, 378, "right"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وتر",
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نوط",
                            "https://ablibrary.net/book_content/b/3499/178?lang=ar",
                        ])
                        self.assertEqual(entry["visual_verification"]["status"], "printed_form_verified_open_gloss_discrepancy")
                    elif entry["id"] == "ind_noun_environment_20261026_038":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (384, 386, "right"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/يبس",
                            "https://quran.ksu.edu.sa/tafseer/katheer/sura12-aya43.html",
                        ])
                    elif entry["id"] == "ind_noun_environment_20261026_054":
                        p = entry["source_provenance"]
                        self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (385, 387, "right"))
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبع",
                            "https://quran.ksu.edu.sa/tafseer/tabary/sura17-aya90.html",
                        ])
                    elif entry["id"] in {"ind_noun_education_20261025_123",
                                         "ind_noun_education_20261025_125",
                                         "ind_noun_education_20261025_128"}:
                        ref, = entry["book_references"]
                        self.assertEqual(entry["sources"],
                                         [*ref["editorial_authority_urls"], ref["source_url"]])
                    elif entry["id"] == "ind_noun_transport_20261026_099":
                        # Topic 8 review checked this existing pilot alias independently;
                        # no textbook reference or new ID was added.
                        self.assertEqual(entry["sources"], [
                            "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طير",
                        ])
                        self.assertEqual(entry["example_evidence"], ["editorial_example_i3rab_reviewed"])
                    else:
                        self.assertEqual(entry["sources"], [], lemma)
            for field in ("grammar","collocations","examples_ar","synonyms","antonyms","additional_meanings_ar"):
                self.assertIsInstance(entry[field],list,lemma)
            arabic=[lemma,entry["meaning_ar"],entry["usage_note_ar"]]
            for field in ("grammar","collocations","examples_ar","additional_meanings_ar","synonyms","antonyms"):
                arabic.extend(entry[field])
            self.assertIsNone(UNEXPECTED.search(" ".join(arabic)),lemma)
        for lemma in ("جَفَافٌ", "مَعْدِنٌ", "جَذْرٌ", "عَامِلٌ", "وَسِيطٌ"):
            articles = [entry for entry in entries if entry["arabic"] == lemma]
            self.assertEqual(len(articles), 1, lemma)
            self.assertTrue(articles[0]["additional_meanings_ar"], lemma)
        merged={entry["arabic"] for entry in load_corpus()["entries"]}
        self.assertTrue({entry["arabic"] for entry in entries}.issubset(merged))

if __name__=="__main__":
    unittest.main()
