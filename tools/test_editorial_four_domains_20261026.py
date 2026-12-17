"""Acceptance checks for the 2026-10-26 independent Arabic dictionary batches.

Content is editorial and does not assert any textbook unit provenance.
"""
import json
import re
import unittest
import unicodedata

from validate_dictionary import ROOT, load_corpus, textbook_position

DOMAINS = ("architecture", "culinary", "agriculture", "astronomy")
CHUNKS = [f"assets/data/entries_editorial_{name}_20261026.json" for name in DOMAINS]
DIACRITICS = re.compile(r"[\u064b-\u0652]")
BAD_SCRIPTS = re.compile(r"[A-Za-zА-Яа-яЁё]")


class ExpandedDictionary20261026Tests(unittest.TestCase):
    def test_large_new_batches_registered_with_full_editorial_fields(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text("utf-8"))
        all_entries = []
        for path in CHUNKS:
            self.assertIn(path, manifest["files"])
            doc = json.loads((ROOT / path).read_text("utf-8"))
            self.assertEqual(doc["schema_version"], 3)
            self.assertEqual(doc["source_status"], "original_independent_arabic_lexicon_not_textbook_collated")
            self.assertEqual(len(doc["entries"]), {"architecture": 166, "culinary": 182, "agriculture": 187, "astronomy": 225}[path.split("_editorial_")[1].removesuffix("_20261026.json")], path)
            all_entries.extend(doc["entries"])
        self.assertEqual(len(all_entries), 760)
        self.assertEqual(len(all_entries), len({e["id"] for e in all_entries}))
        self.assertEqual(len(all_entries), len({e["arabic"] for e in all_entries}))
        headwords = {unicodedata.normalize("NFC", e["arabic"]) for e in all_entries}
        for expected in ("كُسُوفٌ حَلَقِيٌّ", "مَرْكَبَةٌ جَوَّالَةٌ", "مَخْبُوزَاتٌ", "جَرَانِيتٌ"):
            self.assertIn(unicodedata.normalize("NFC", expected), headwords)
        merged = {e["arabic"] for e in load_corpus()["entries"]}
        for entry in all_entries:
            word = entry["arabic"]
            self.assertIn(word, merged)
            self.assertTrue(DIACRITICS.search(word), word)
            self.assertGreaterEqual(len(entry["meaning_ar"]), 25, word)
            self.assertGreaterEqual(len(entry["usage_note_ar"]), 18, word)
            self.assertTrue(entry["grammar"], word)
            self.assertTrue(entry["collocations"], word)
            self.assertTrue(entry["examples_ar"], word)
            for ref in entry["book_references"]:
                textbook_position(ref)
            if entry["id"] == "editorial_astronomy_20261026_014":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 14))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"]), (33, 163))
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/شمس", entry["sources"])
            elif entry["id"] == "editorial_agriculture_20261026_070":
                ref, theme10 = entry["book_references"]
                self.assertEqual((theme10["book"], theme10["part"], theme10["chapter"]), (3, 2, 10))
                self.assertEqual((theme10["printed_glossary_position"], theme10["pdf_lesson_page"]), (26, 43))
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 4, 70))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (21, 228, 105))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/رعي", entry["sources"])
            elif entry["id"] in {'editorial_culinary_20261026_118', 'editorial_agriculture_20261026_110'}:
                expected = {'editorial_culinary_20261026_118': (31, None), 'editorial_agriculture_20261026_110': (29, 'فول')}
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
            elif entry["id"] == "editorial_culinary_20261026_058":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 16))
                self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (25, 398, 192))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/خلط",
                              entry["sources"])
            elif entry["id"] == "editorial_culinary_20261026_007":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (3, 2, 10, 74))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"]), (47, 200))
                self.assertNotIn("pdf_lesson_page", ref)
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدر",
                ])
            elif entry["id"] == "editorial_architecture_20261026_008":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"],
                                  ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (4, 1, 5, 23, 219, 119))
                self.assertEqual(ref["printed_headword"], "رُواقٌ")
                self.assertEqual(word, "رِوَاقٌ")
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=119",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/روق",
                    "https://ziydia.com/book/503/page/6266/13",
                    "https://azhar.eg/alazhar/تاريخ-الجامع-الازهر",
                ])
            elif entry["id"] == "editorial_culinary_20261026_030":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 1, 6))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"], ref["pdf_lesson_page"]),
                                 (13, 219, 143))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=143",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خبز",
                ])
            elif entry["id"] == "editorial_agriculture_20261026_094":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (4, 2, 10, 14, 259, 43))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=43",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قلم",
                    "https://sunnah.com/bukhari:5889",
                    "https://almougem.com/search.php?mdatabase=lmougem&query=قلم",
                ])
            elif entry["id"] == "editorial_agriculture_20261026_040":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["source_provenance"]["printed_page"], 67)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/بذر",
                ])
            elif entry["id"] == "editorial_culinary_20261026_116":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["source_provenance"]["printed_page"], 68)
                self.assertEqual(entry["sources"], ['https://www.arabicterminology.com/content/بَسْكَويت-جمع', 'https://ar.etymodb.com/word/بسكويت'])
            elif entry["id"] == "editorial_culinary_20261026_098":
                self.assertEqual(entry["source_provenance"]["printed_page"], 71)
                self.assertIn("https://usul.ai/ar/t/dictionary-of-linguistic-correctness/199", entry["sources"])
            elif entry["id"] == "editorial_culinary_20261026_021":
                self.assertEqual(entry["source_provenance"]["printed_page"], 82)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صفو",
                    "https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/a8376aea-1bc3-49d4-9027-aed900b555af/1",
                ])
            elif entry["id"] == "editorial_culinary_20261026_140":
                self.assertEqual(entry["source_provenance"]["printed_page"], 83)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طهر"])
            elif entry["id"] == "editorial_architecture_20261026_007":
                self.assertEqual(entry["source_provenance"]["printed_page"], 73)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/بهو"])
            elif entry["id"] == "editorial_culinary_20261026_107":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (117, 121))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حسو'])
            elif entry["id"] == "editorial_architecture_20261026_075":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (119, 123))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/حصى', 'https://sunnah.com/muslim:857a'])
            elif entry["id"] == "editorial_agriculture_20261026_074":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (120, 124))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حظر'])
            elif entry["id"] == "editorial_time_20261026_079":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (120, 124))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حضر'])
            elif entry["id"] == "editorial_culinary_20261026_114":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (123, 127))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حلو'])
            elif entry["id"] == "editorial_culinary_20261026_033":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (142, 146))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دقق"])
            elif entry["id"] == "editorial_architecture_20261026_120":
                meta = entry["source_provenance"]
                self.assertEqual((meta["printed_page"], meta["pdf_page"]), (154, 158))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/رخم"])
            elif entry["id"] == "editorial_agriculture_20261026_070":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["cross_reference"]), (157, 161, "رَعَى"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/رعي"])
            elif entry["id"] == "editorial_culinary_20261026_032":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (157, 161))
                self.assertEqual(entry["source_provenance"]["printed_plurals"], ["أَرْغِفَةٌ"])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/رغف"])
            elif entry["id"] == "editorial_agriculture_20261026_001":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/زرع"])
                printed = entry["source_provenance"]
                self.assertEqual((printed["printed_page"], printed["pdf_page"], printed["cross_reference"]),
                                 (166, 170, "زَرَعَ"))
            elif entry["id"] == "editorial_agriculture_20261026_065":
                printed = entry["source_provenance"]
                self.assertEqual((printed["printed_page"], printed["pdf_page"], printed["quran_reference"]),
                                 (183, 187, "2:261"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سنبل",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura2-aya261.html",
                ])
            elif entry["id"] == "editorial_architecture_20261026_165":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"]), (200, 204))
                self.assertIn("https://www.winter.group.shef.ac.uk/webelements/iron/chemistry.html", entry["sources"])
            elif entry["id"] == "editorial_agriculture_20261026_083":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"]), (209, 213))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضرع",
                    "https://ar.wikisource.org/wiki/لسان_العرب/حرف_الضاد",
                ])
            elif entry["id"] == "editorial_culinary_20261026_004":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"]), (213, 217))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طهو"])
            elif entry["id"] == "editorial_agriculture_20261026_111":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["quran_reference"]),
                                 (229, 234, "2:61"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدس",
                    "https://quran.com/2/61",
                ])
            elif entry["id"] == "editorial_culinary_20261026_121":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (232, 237, "left"))
                self.assertEqual(entry["example_evidence"][1], "printed_quran_excerpt")
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عسل",
                    "https://quran.com/47/15",
                ])
            elif entry["id"] == "editorial_agriculture_20261026_068":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_segment"]),
                                 (236, 241, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/علف"])
            elif entry["id"] == "editorial_agriculture_20261026_121":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (239, 244, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عنقد"])
            elif entry["id"] in {"editorial_culinary_20261026_036", "editorial_agriculture_20261026_045"}:
                p = entry["source_provenance"]
                expected = {"editorial_culinary_20261026_036": ("right", "غربل"),
                            "editorial_agriculture_20261026_045": ("left", "غرس")}
                column, root = expected[entry["id"]]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (245, 250, column))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root])
            elif entry["id"] == "editorial_astronomy_20261026_143":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (246, 251, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/غرب', 'https://quran.com/20/130'])
            elif entry["id"] == "editorial_architecture_20261026_011":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (260, 265, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فني'])
            elif entry["id"] == "editorial_agriculture_20261026_003":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (260, 265, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فلح'])
            elif entry["id"] == "editorial_culinary_20261026_111":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (258, 263, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فطر'])
            elif entry["id"] == "editorial_astronomy_20261026_003":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (258, 263, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فضو'])
            elif entry["id"] == "editorial_culinary_20261026_053":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (256, 261, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرن"])
            elif entry["id"] == "editorial_architecture_20261026_015":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (266, 271, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبب"])
            elif entry["id"] == "editorial_culinary_20261026_048":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (267, 272, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدر", "https://quran.com/34/13"])
            elif entry["id"] in {"editorial_agriculture_20261026_072", "editorial_agriculture_20261026_117"}:
                source = entry["source_provenance"]
                root, column = ("قطع", "left") if entry["id"].endswith("_072") else ("قطن", "right")
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (273, 278, column))
                self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
            elif entry["id"] == "editorial_agriculture_20261026_113":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (275, 280, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قمح'])
            elif entry["id"] == "editorial_culinary_20261026_175":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (276, 281, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قوم"])
            elif entry["id"] == "editorial_culinary_20261026_115":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (284, 289, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كعك'])
            elif entry["id"] == "editorial_astronomy_20261026_037":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (288, 293, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كوكب', 'https://quran.com/24/35', 'https://science.nasa.gov/solar-system/planets/what-is-a-planet/'])
            elif entry["id"] == "editorial_astronomy_20261026_005":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (288, 293, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كون'])
            elif entry["id"] == "editorial_agriculture_20261026_073":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (299, 302, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مشي"])
            elif entry["id"] == "editorial_agriculture_20261026_058":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (307, 310, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حصل"])
            elif entry["id"] == "editorial_culinary_20261026_031":
                self.assertEqual(entry["source_provenance"]["printed_page"], 308)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خبز"])
            elif entry["id"] == "editorial_culinary_20261026_106":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (314, 317, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرق", "https://sunnah.com/muslim:2625a"])
            elif entry["id"] == "editorial_agriculture_20261026_069":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["quran_reference"]), (314, 317, "87:4"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رعي",
                    "https://quran.com/87/4",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كلأ",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رتع",
                ])
            elif entry["id"] in {"editorial_agriculture_20261026_002", "editorial_agriculture_20261026_005"}:
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (315, 318, "right" if entry["id"].endswith("_002") else "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/زرع"])
            elif entry["id"] == "editorial_architecture_20261026_035":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (316, 319, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/زلج', 'https://www.arabicacademy.gov.eg/ar/محرك-البحث/Bolt', 'https://www.arabicacademy.gov.eg/ar/search_engine/roots/ترباس'])
            elif entry["id"] == "editorial_architecture_20261026_093":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (319, 322, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سمر"])
            elif entry["id"] == "editorial_culinary_20261026_001":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (323, 326, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طبخ"])
            elif entry["id"] == "editorial_architecture_20261026_092":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (324, 327, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طرق"])
            elif entry["id"] == "editorial_culinary_20261026_067":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (328, 331, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غرف"])
            elif entry["id"] == "editorial_culinary_20261026_059":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (330, 333, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرم"])
            elif entry["id"] == "editorial_architecture_20261026_036":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (331, 334, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبض"])
            elif entry["id"] == "editorial_culinary_20261026_007":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (331, 334, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدر"])
            elif entry["id"] == "editorial_culinary_20261026_050":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (332, 335, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قلي"])
            elif entry["id"] == "editorial_architecture_20261026_098":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (341, 344, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر"])
            elif entry["id"] == "editorial_culinary_20261026_054":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وقد"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 346)
            elif entry["id"] == "editorial_astronomy_20261026_169":
                self.assertEqual(entry["source_provenance"]["printed_page"], 364)
                self.assertIn("https://science.nasa.gov/solar-system/meteors-meteorites/", entry["sources"])
            elif entry["id"] == "editorial_astronomy_20261026_013":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (352, 355, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نجم", "https://quran.com/16/12", "https://science.nasa.gov/universe/stars/"])
            elif entry["id"] == "editorial_culinary_20261026_035":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (353, 356, "left"))
                self.assertEqual(p["evidence_scope"], "standalone_headword_and_cross_reference_botanical_sense_only")
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نخل"])
            elif entry["id"] == "editorial_agriculture_20261026_122":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (354, 357, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نخل"])
            elif entry["id"] == "editorial_culinary_20261026_174":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (362, 365, "right"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نكه",
                    "https://www.arabicterminology.com/content/نَكْهَة-مفرد",
                ])
            else:
                self.assertEqual(entry["sources"], [], word)
            for field in ("additional_meanings_ar", "grammar", "collocations", "examples_ar", "synonyms", "antonyms"):
                self.assertIsInstance(entry[field], list, (word, field))
            prose = [word, entry["meaning_ar"], entry["usage_note_ar"]]
            prose.extend(s for field in ("additional_meanings_ar", "grammar", "collocations", "examples_ar", "synonyms", "antonyms") for s in entry[field])
            self.assertFalse(BAD_SCRIPTS.search(" ".join(prose)), word)


if __name__ == "__main__":
    unittest.main()
