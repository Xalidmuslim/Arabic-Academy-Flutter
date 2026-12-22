"""Acceptance: independent Arabic-Arabic lexicon for arts, sport and planning.

Original independent cards; a documented later textbook link may apply to a specific sense.
CI is intentionally content-only: no Flutter or Android build.
"""
import json
import re
import unittest
import unicodedata
from pathlib import Path
from validate_dictionary import ROOT, load_corpus

DOMAINS = ("arts_media", "sports_recreation", "time_planning")
CHUNKS = [f"assets/data/entries_nouns_{domain}_20261026.json" for domain in DOMAINS]
DIACRITICS = re.compile(r"[\u064b-\u0652]")
NON_ARABIC_SCRIPTS = re.compile(r"[A-Za-zА-Яа-яЁё]")
UNVOWELLED = re.compile(r"[\u064b-\u065f\u0670\u06d6-\u06ed]")


class NewDomainNounsTest(unittest.TestCase):
    def test_articles_are_registered_unique_and_well_formed(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text("utf-8"))
        cards = []
        for filename in CHUNKS:
            self.assertIn(filename, manifest["files"], filename)
            chunk = json.loads((ROOT / filename).read_text("utf-8"))
            self.assertEqual(chunk["schema_version"], 3)
            self.assertEqual(chunk["source_status"], "original_independent_arabic_lexicon_not_textbook_collated")
            self.assertGreaterEqual(len(chunk["entries"]), {"arts_media": 160, "sports_recreation": 218, "time_planning": 164}[filename.split("_nouns_")[1].removesuffix("_20261026.json")], filename)
            cards.extend(chunk["entries"])
        self.assertGreaterEqual(len(cards), 542)
        self.assertEqual(len(cards), len({entry["id"] for entry in cards}))
        self.assertEqual(len(cards), len({entry["arabic"] for entry in cards}))
        for entry in cards:
            lemma = entry["arabic"]
            self.assertTrue(DIACRITICS.search(lemma), lemma)
            self.assertGreaterEqual(len(entry["meaning_ar"]), 25, lemma)
            self.assertGreaterEqual(len(entry["usage_note_ar"]), 18, lemma)
            for field in ("grammar", "collocations", "examples_ar"):
                self.assertTrue(entry[field], (lemma, field))
            if entry["id"] == "editorial_time_20261026_004":
                (ref,) = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 1, 5))
                self.assertEqual(ref["printed_glossary_position"], 4)
                self.assertEqual(ref["printed_lesson_page"], 117)
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertTrue(entry["meaning_ar"].startswith("وَحْدَةٌ"))
                self.assertTrue(any(x.startswith("صِفَةٌ") for x in entry["additional_meanings_ar"]))
            elif entry["id"] == "editorial_time_20261026_008":
                (ref,) = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 10))
                self.assertEqual(ref["printed_glossary_position"], 38)
                self.assertEqual(ref["printed_lesson_page"], 266)
                self.assertIn(ref["source_url"], entry["sources"])
            elif entry["id"] == "editorial_sports_20261026_013":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 14))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_lesson_page"]), (34, 160))
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
            elif entry["id"] == "editorial_time_20261026_013":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 4, 86))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (40, 228, 77, 105))
            elif entry["id"] == "editorial_time_20261026_036":
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 5, 84))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"]), (43, 229))
                self.assertNotIn("pdf_lesson_page", ref)
            elif entry["id"] == "editorial_sports_20261026_100":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                        "printed_glossary_position", "pdf_glossary_page",
                                                        "printed_lesson_page", "pdf_lesson_page")),
                                 (2, 2, 9, "print_textbook_index_position", 43, 228, 237, 31))
                self.assertEqual(ref["printed_headword"], "عَدّاء")
            elif entry["id"] == "editorial_arts_20261026_122":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                        "printed_glossary_position", "pdf_glossary_page",
                                                        "printed_lesson_page", "pdf_lesson_page")),
                                 (3, 2, 11, "print_textbook_index_position", 5, 200, 246, 62))
                self.assertEqual(ref["printed_headword"], "إِلْقَاءٌ")
            elif entry["id"] == "editorial_time_20261026_085":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                        "printed_glossary_position", "pdf_glossary_page",
                                                        "printed_lesson_page", "pdf_lesson_page")),
                                 (3, 2, 12, "print_textbook_index_position", 26, 200, 266, 82))
                self.assertEqual(ref["printed_headword"], "دَوَامٌ")
            elif entry["id"] == "editorial_time_20261026_003":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                        "printed_glossary_position", "pdf_glossary_page",
                                                        "printed_lesson_page", "pdf_lesson_page")),
                                 (3, 2, 12, "print_textbook_index_position", 43, 200, 267, 83))
                self.assertEqual(ref["printed_headword"], "لَحْظَةٌ")
            elif entry["id"] == "editorial_time_20261026_093":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"]),
                                 (4, 1, 6, 17))
                self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (201, 219, 125, 143))
            elif entry["id"] == "editorial_time_20261026_012":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"]), (4, 2, 15, 19))
                self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (435, 219, 377, 161))
            else:
                self.assertEqual(entry["book_references"], [], lemma)
            if entry["id"] == "editorial_time_20261026_004":
                self.assertIn("https://www.masaha.org/book/view/2505/page/518", entry["sources"])
            elif entry["id"] == "editorial_time_20261026_008":
                self.assertEqual(
                    [source.rsplit("#page=", 1)[-1] for source in entry["sources"]],
                    ["259", "50", "66"],
                )
            elif entry["id"] == "editorial_sports_20261026_013":
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/شوط", entry["sources"])
            elif entry["id"] == "editorial_time_20261026_013":
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرن", entry["sources"])
            elif entry["id"] == "editorial_time_20261026_065":
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/روح"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 45)
            elif entry["id"] == "editorial_time_20261026_036":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/فتر",
                ])
            elif entry["id"] == "editorial_sports_20261026_100":
                self.assertIn(ref["source_url"], entry["sources"])
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدو", entry["sources"])
            elif entry["id"] == "editorial_arts_20261026_122":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=62",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لقي",
                ])
            elif entry["id"] == "editorial_time_20261026_085":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=82",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دوم",
                ])
            elif entry["id"] == "editorial_time_20261026_003":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=83",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لحظ",
                ])
            elif entry["id"] == "editorial_time_20261026_093":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=143",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خطط",
                ])
            elif entry["id"] == "editorial_sports_20261026_025":
                self.assertEqual(entry["source_provenance"]["printed_page"], 82)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شجع",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثبط",
                ])
            elif entry["id"] == "editorial_time_20261026_012":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=161",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عقد",
                ])
            else:
                if entry["id"] == "editorial_time_20261026_073":
                    self.assertEqual(entry["source_provenance"]["printed_page"],60)
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضبط",entry["sources"])
                elif entry["id"] == "editorial_time_20261026_024":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 95)
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وقت"])
                elif entry["id"] == "editorial_time_20261026_042":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 74)
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/أجل"])
                elif entry["id"] == "editorial_time_20261026_112":
                    self.assertEqual(entry["source_provenance"]["printed_column_positions"], [9, 10])
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كلف"])
                elif entry["id"] == "editorial_arts_20261026_033":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 90)
                    self.assertEqual(entry["source_provenance"]["quran_reference"], "21:52")
                    self.assertEqual(entry["sources"], [
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مثل",
                        "https://quran.ksu.edu.sa/tafseer/tabary/sura21-aya52.html",
                    ])
                elif entry["id"] == "editorial_sports_20261026_098":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 103)
                    self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/جري'])
                elif entry["id"] == "editorial_time_20261026_079":
                    self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (120, 124))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حضر"])
                elif entry["id"] == "editorial_sports_20261026_159":
                    self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (137, 141))
                    self.assertEqual(entry["sources"], [
                        'https://www.arabicacademy.gov.eg/ar/search_engine/roots/خيم',
                    ])
                elif entry["id"] == "editorial_time_20261026_005":
                    self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (142, 146))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دقق"])
                elif entry["id"] == "editorial_time_20261026_002":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["cross_reference"]), (167, 171, "زَمَانٌ"))
                    self.assertEqual(p["printed_plurals"], ["أَزْمَانٌ", "أَزْمِنَةٌ"])
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/زمن"])
                elif entry["id"] == "editorial_time_20261026_006":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 172)
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سوع",
                                                        "https://quran.com/30/55", "https://quran.com/16/77",
                                                       "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=212",
                                                       "https://archive.org/download/lis_ln13/lisanerab_ln1301_1.pdf#page=213",
                                                       "https://archive.org/download/12383/12383.pdf#page=176"])
                elif entry["id"] == "editorial_sports_20261026_167":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (177, 181, "right"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سرج"])
                    self.assertEqual(entry["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
                elif entry["id"] == "editorial_arts_20261026_134":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (214, 218, "left"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طبل"])
                elif entry["id"] == "editorial_time_20261026_080":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (250, 255, "right"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غيب"])
                elif entry["id"] == "editorial_time_20261026_138":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]),
                                     (241, 246, "right"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عود",
                                                       "https://quran.com/5/114"])
                elif entry["id"] == "editorial_time_20261026_139":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_segment"]),
                                     (234, 239, "right_tail"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عطل"])
                elif entry["id"] == "editorial_arts_20261026_008":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (255, 260, "left"))
                    self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرش'])
                elif entry["id"] == "editorial_sports_20261026_166":
                    source = entry["source_provenance"]
                    self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (252, 257, "right"))
                    self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرس'])
                elif entry["id"] == "editorial_sports_20261026_169":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (238, 243, "left"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عنن"])
                elif entry["id"] == "editorial_sports_20261026_017":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (261, 266, "left"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فوز", "https://quran.com/9/89", "https://quran.com/61/12"])
                elif entry["id"] == "editorial_sports_20261026_020":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (278, 283, "right"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كأس", "https://quran.com/37/45"])
                elif entry["id"] == "editorial_sports_20261026_202":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (293, 297, "right"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لغز"])
                elif entry["id"] == "editorial_sports_20261026_011":
                    provenance = entry["source_provenance"]
                    self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (300, 303, "left"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/بري"])
                elif entry["id"] == "editorial_arts_20261026_085":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 309)
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خرج"])
                elif entry["id"] == "editorial_time_20261026_035":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 310)
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مدد"])
                elif entry["id"] == "editorial_arts_20261026_087":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (338, 341, "right"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مثل"])
                elif entry["id"] == "editorial_arts_20261026_114":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (319, 322, "right"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سرح"])
                elif entry["id"] == "editorial_sports_20261026_190":
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نزه"])
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (354, 357, "left"))
                elif entry["id"] == "editorial_sports_20261026_075":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (323, 326, "right"))
                    self.assertEqual(p["printed_headword"], "مِضْرَبٌ")
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضرب"])
                elif entry["id"] == "editorial_time_20261026_031":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (340, 343, "right"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نبه"])
                elif entry["id"] == "editorial_time_20261026_053":
                    self.assertEqual(entry["book_references"], [])
                    self.assertEqual(entry["sources"], [
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/همم",
                        "https://www.nu.edu.ye/wp-content/uploads/2014/01/قرارات-مجمع-اللغة-العربية-بالقاهرة.pdf#page=27",
                        "https://www.islamarchive.cc/maagem?search=مُهِمَّة",
                        "https://almustashar.ksaa.gov.sa/bank/5488",
                        "https://khzanah.com/books/2219?pageIndex=30",
                    ])
                    self.assertEqual(entry["source_provenance"]["printed_page"], 343)
                elif entry["id"] == "editorial_time_20261026_074":
                    self.assertEqual(entry["book_references"], [])
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وظب"])
                    self.assertEqual(entry["source_provenance"]["printed_page"], 344)
                elif entry["id"] == "editorial_time_20261026_038":
                    self.assertEqual(entry["book_references"], [])
                    self.assertEqual(entry["sources"], [
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وعد",
                        "https://quran.ksu.edu.sa/tafseer/tabary/sura11-aya81.html",
                        "https://www.arabdict.com/ar/عربي-عربي/مَوْعِد",
                    ])
                    self.assertEqual(entry["source_provenance"]["printed_page"], 346)
                elif entry["id"] == "editorial_arts_20261026_127":
                    self.assertEqual(entry["book_references"], [])
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نغم"])
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (359, 362, "right"))
                elif entry["id"] == "editorial_time_20261026_097":
                    p = entry["source_provenance"]
                    self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (367, 370, "left"))
                    self.assertEqual((p["printed_continuation_page"], p["pdf_continuation_page"]), (368, 371))
                    self.assertEqual(entry["sources"], [
                        "https://www.arabicacademy.gov.eg/ar/search_engine/roots/هدف",
                        "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/الهدف",
                    ])
                elif entry["id"] == "editorial_sports_20261026_018":
                    provenance = entry["source_provenance"]
                    self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (369, 372, "left"))
                    self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/هزم"])
                else:
                    self.assertEqual(entry["sources"], [], lemma)
            for field in ("grammar", "collocations", "examples_ar", "additional_meanings_ar",
                          "synonyms", "antonyms"):
                self.assertIsInstance(entry[field], list, lemma)
            lexical = [lemma, entry["meaning_ar"], entry["usage_note_ar"]]
            lexical += [v for field in ("grammar", "collocations", "examples_ar", "additional_meanings_ar",
                                       "synonyms", "antonyms") for v in entry[field]]
            self.assertFalse(NON_ARABIC_SCRIPTS.search(" ".join(lexical)), lemma)
        sports = json.loads((ROOT / CHUNKS[1]).read_text("utf-8"))["entries"]
        nfc = lambda word: unicodedata.normalize("NFC", word)
        sports_by_word = {nfc(entry["arabic"]): entry for entry in sports}
        self.assertIn(nfc("سِبَاقُ سُرْعَةٍ"), sports_by_word)
        self.assertIn(nfc("سِبَاقُ تَحَمُّلٍ"), sports_by_word)
        self.assertNotIn(nfc("سَبَاقُ سُرْعَةٍ"), sports_by_word)
        self.assertIn("غِطَاءٌ وَاقٍ صُلْبٌ", sports_by_word[nfc("خُوذَةُ دَرَّاجَةٍ")]["meaning_ar"])
        corpus = {item["arabic"] for item in load_corpus()["entries"]}
        self.assertTrue({entry["arabic"] for entry in cards}.issubset(corpus))


if __name__ == "__main__":
    unittest.main()
