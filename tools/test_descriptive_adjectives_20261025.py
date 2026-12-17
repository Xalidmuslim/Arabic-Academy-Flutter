"""Validate independent fully vocalized Arabic descriptive lexicon chunks.

This is a structural/integration gate, not linguistic proof or textbook collation.
"""
import json
import re
import unittest
from unicodedata import normalize

from validate_dictionary import ROOT, load_corpus, textbook_position

CHUNKS = [
    "assets/data/entries_adjectives_character_20261025.json",
    "assets/data/entries_adjectives_cognition_20261025.json",
    "assets/data/entries_adjectives_material_20261025.json",
    "assets/data/entries_adjectives_context_20261025.json",
]
DIACRITIC = re.compile(r"[\u064b-\u0652]")
INVALID = re.compile(r"[A-Za-zА-Яа-яЁё]")


class DescriptiveAdjectiveBatchTest(unittest.TestCase):
    def test_large_batch_merges_into_corpus(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text(encoding="utf-8"))
        all_cards = []
        for name in CHUNKS:
            self.assertIn(name, manifest["files"])
            chunk = json.loads((ROOT / name).read_text(encoding="utf-8"))
            self.assertEqual(chunk["schema_version"], 3)
            self.assertEqual(chunk["source_status"], "independent_adjective_lexicon_not_textbook_collated")
            self.assertGreaterEqual(len(chunk["entries"]), 90, name)
            all_cards.extend(chunk["entries"])

        self.assertGreaterEqual(len(all_cards), 470)
        self.assertEqual(len(all_cards), len({e["id"] for e in all_cards}))
        self.assertEqual(len(all_cards), len({e["arabic"] for e in all_cards}))

        for entry in all_cards:
            word = entry["arabic"]
            self.assertRegex(word, DIACRITIC)
            self.assertGreaterEqual(len(entry["meaning_ar"]), 32, word)
            self.assertGreaterEqual(len(entry["usage_note_ar"]), 20, word)
            self.assertTrue(entry["examples_ar"], word)
            self.assertTrue(entry["collocations"], word)
            self.assertTrue(entry["grammar"], word)
            grammar = normalize("NFC", " ".join(entry["grammar"]))
            feminine_label = normalize("NFC", "الْمُؤَنَّثُ")
            self.assertIn("صِفَةٌ", grammar, word)
            self.assertIn(feminine_label, grammar, word)
            feminine = grammar.split(feminine_label, 1)[1].strip()
            self.assertRegex(feminine, DIACRITIC)
            self.assertNotEqual(feminine, word)
            for name in ("grammar", "collocations", "examples_ar", "additional_meanings_ar", "synonyms", "antonyms"):
                self.assertIsInstance(entry[name], list, word)
            for ref in entry["book_references"]:
                textbook_position(ref)
            if entry["id"] == "ind_adjective_character_20261025_008":
                second, eighth = entry["book_references"]
                self.assertEqual((second["book"], second["part"], second["chapter"]), (3, 1, 2))
                self.assertEqual((textbook_position(second), second["printed_lesson_page"], second["pdf_lesson_page"]), (24, 23, 49))
                self.assertEqual((eighth["book"], eighth["part"], eighth["chapter"]), (3, 1, 8))
                self.assertEqual((textbook_position(eighth), eighth["printed_lesson_page"], eighth["pdf_lesson_page"]), (36, 149, 175))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/صدق", entry["sources"])
            elif entry["id"] == "ind_adjective_context_20261025_038":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (3, 1, 2))
                self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]), (33, 23, 49))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=49",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ملأ",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_002":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (3, 1, 1))
                self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]), (15, 3, 29))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/سبق", entry["sources"])
            elif entry["id"] == "ind_adjective_cognition_20261025_083":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 16))
                self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]), (45, 403, 197))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/حدد", entry["sources"])
            elif entry["id"] == "ind_adjective_cognition_20261025_073":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 13))
                self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]), (41, 337, 131))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=131",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مكن",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_092":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 15))
                self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]), (36, 376, 170))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/صنع", entry["sources"])
            elif entry["id"] == "ind_adjective_context_20261025_121":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 13))
                self.assertEqual(textbook_position(ref), 9)
                self.assertNotIn("pdf_lesson_page", ref)
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/أصل",
                ])
            elif entry["id"] == "ind_adjective_material_20261025_006":
                self.assertIn("https://www.islamweb.net/ar/library/content/122/7960/ملس", entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 31)
            elif entry["id"] in {"ind_adjective_context_20261025_040", "ind_adjective_character_20261025_010"}:
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/أمن", entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 31)
            elif entry["id"] == "ind_adjective_character_20261025_056":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/محرك-البحث/اجتمع", entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 40)
            elif entry["id"] == "ind_adjective_context_20261025_057":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قصد", entry["sources"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 54)
            elif entry["id"] == "ind_adjective_context_20261025_147":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/ألف", entry["sources"])
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual(ref["printed_glossary_position"], 35)
                self.assertEqual(ref["printed_lesson_page"], 333)
            elif entry["id"] == "ind_adjective_material_20261025_003":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قسو", entry["sources"])
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual(ref["printed_glossary_position"], 29)
                self.assertEqual(ref["printed_lesson_page"], 333)
            elif entry["id"] == "ind_adjective_context_20261025_110":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/طلب", entry["sources"])
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 9))
                self.assertEqual(textbook_position(ref), 34)
                self.assertEqual(ref["printed_lesson_page"], 240)
            elif entry["id"] == "ind_adjective_cognition_20261025_097":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/فيد", entry["sources"])
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (1, 2, 12))
                self.assertEqual(textbook_position(ref), 38)
                self.assertEqual(ref["printed_lesson_page"], 320)
            elif entry["id"] == "ind_adjective_context_20261025_005":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/مضي", entry["sources"])
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 1, 1))
                self.assertEqual(textbook_position(ref), 57)
                self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (15, 43))
            elif entry["id"] == "ind_adjective_character_20261025_054":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قلق", entry["sources"])
                ref, = entry["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 3, 94))
                self.assertEqual(textbook_position(ref), 55)
                self.assertEqual((ref["pdf_glossary_page"], ref["printed_lesson_page"],
                                  ref["pdf_lesson_page"]), (228, 50, 78))
            elif entry["id"] == "ind_adjective_context_20261025_101":
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خير",
                ])
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 5, 46))
                self.assertEqual(textbook_position(ref), 4)
                self.assertNotIn("pdf_lesson_page", ref)
            elif entry["id"] in {"ind_adjective_character_20261025_050", "ind_adjective_material_20261025_104"}:
                roots = {"ind_adjective_character_20261025_050": ("فأل", 52),
                         "ind_adjective_material_20261025_104": ("خلف", 54)}
                root, pos = roots[entry["id"]]
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root, entry["sources"])
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 1, 6))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (pos, 229, 148))
                if entry["id"] == "ind_adjective_material_20261025_104":
                    self.assertEqual(entry["source_provenance"]["printed_page"], 309)
                    self.assertIn("https://quran.com/51/8", entry["sources"])
            elif entry["id"] == "ind_adjective_cognition_20261025_031":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/رسم", entry["sources"])
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 1, 7))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (31, 229, 187))
            elif entry["id"] == "ind_adjective_context_20261025_033":
                bare, definite = entry["book_references"]
                self.assertEqual((textbook_position(bare), textbook_position(definite)), (31, 32))
                self.assertNotIn("pdf_lesson_page", bare)
                self.assertEqual(definite["pdf_lesson_page"], 196)
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/عمم", entry["sources"])
            elif entry["id"] == "ind_adjective_context_20261025_018":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 10))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (45, 228, 259, 53))
                self.assertEqual(ref["printed_headword"], "مُسْتَمِرَّة")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرر", entry["sources"])
            elif entry["id"] == "ind_adjective_context_20261025_032":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 10))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (26, 228, 267, 61))
                self.assertEqual(ref["printed_headword"], "خاصَّة")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/خصص", entry["sources"])
            elif entry["id"] == "ind_adjective_material_20261025_096":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 9))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (54, 228, 233, 27))
                self.assertEqual(ref["printed_headword"], "مُتَّصِلَة")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/وصل", entry["sources"])
            elif entry["id"] == "ind_adjective_context_20261025_153":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 10))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (49, 228, 254, 48))
                self.assertEqual(ref["printed_headword"], "مُهِمّ")
            elif entry["id"] == "ind_adjective_context_20261025_050":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (41, 228, 285, 79))
                self.assertEqual(ref["printed_headword"], "صالِحٌ")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/صلح", entry["sources"])
            elif entry["id"] == "ind_adjective_context_20261025_044":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (59, 228, 289, 83))
                self.assertEqual(ref["printed_headword"], "مَوْجود")
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/وجد", entry["sources"])
            elif entry["id"] == "ind_adjective_context_20261025_093":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 13))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_glossary_page"],
                                  ref["pdf_glossary_page"], ref["printed_lesson_page"],
                                  ref["pdf_lesson_page"]), (20, 435, 229, 333, 127))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=127",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زرع",
                    "https://sina.birzeit.edu/qabas/lemma/202002387",
                ])
                self.assertEqual(entry["source_provenance"]["printed_page"], 166)
            elif entry["id"] == "ind_adjective_character_20261025_053":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 14, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("مُطْمَئِنّ", 53, 435, 229, 363, 157))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=157",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طمأن",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura16-aya112.html",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_037":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 15, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("خالِيَة", 25, 435, 229, 385, 179))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_2.pdf#page=179",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خلو",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura69-aya24.html",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/معنى%20خلا",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_192":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 15))
                self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]), (47, 376, 170))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/صوب", entry["sources"])
            elif entry["id"] == "ind_adjective_cognition_20261025_006":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (3, 1, 4))
                self.assertEqual((textbook_position(ref), ref["printed_lesson_page"], ref["pdf_lesson_page"]), (25, 63, 89))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=89",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/شمل",
                ])
            elif entry["id"] == "ind_adjective_material_20261025_040":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 5, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("مُلَوَّنٌ", 37, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (None, None))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لون",
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_001":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 5, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("وَاضِحٌ", 41, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (89, 115))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=115",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/وضح",
                ])
            elif entry["id"] == "ind_adjective_character_20261025_021":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 6, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("حَرِيصٌ", 23, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (108, 134))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=134",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرص",
                    "https://quran.com/9/128",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_051":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 7, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("تَالِفٌ", 10, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (None, None))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/تلف",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ألف",
                ])
            elif entry["id"] == "ind_adjective_character_20261025_009":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (3, 1, 8, 48, 149, 175))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=175",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كذب",
                    "https://quran.com/39/3",
                ])
            elif entry["id"] in {"ind_adjective_character_20261025_013", "ind_adjective_cognition_20261025_063"}:
                pos, printed, pdf, root = (46, 207, 23, "خلص") if entry["id"].endswith("_013") else (50, 206, 22, "نظر")
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (3, 2, 9, pos, printed, pdf))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    f"https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page={pdf}",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root,
                    *(["https://corpus.quran.com/qurandictionary.jsp?q=xlS", "https://quran.com/98/5"]
                      if entry["id"] == "ind_adjective_character_20261025_013" else []),
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_034":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (333, 336, "right"))
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (3, 2, 12, 51, 267, 83))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=200",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_2.pdf#page=83",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كتب",
                ])
            elif entry["id"] == "ind_adjective_character_20261025_002":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (3, 2, 13, 56, 292, 108))
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/كبر", entry["sources"])
            elif entry["id"] == "ind_adjective_character_20261025_073":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (4, 1, 3, 52, 47, 65))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=65",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كرم",
                    "https://quran.com/82/6",
                ])
            elif entry["id"] == "ind_adjective_character_20261025_092":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], textbook_position(ref),
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (4, 1, 6, 29, 125, 143))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=143",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرن",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صلب",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_164":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                    "printed_glossary_position", "pdf_glossary_page", "pdf_lesson_page")),
                    (4, 1, 8, "print_textbook_index_position", 10, 219, 187))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=187",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/أقلم",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_172":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                    "printed_glossary_position", "pdf_glossary_page", "pdf_lesson_page")),
                    (4, 1, 8, "print_textbook_index_position", 48, 219, 187))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=187",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر",
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_078":
                ref, = entry["book_references"]
                self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                    "printed_headword", "printed_glossary_position", "pdf_glossary_page", "pdf_lesson_page")),
                    (4, 2, 9, "print_textbook_index_position", "مَرْفوض", 49, 218, 21))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=21",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رفض",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبل",
                ])
            elif entry["id"] == "ind_adjective_character_20261025_086":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 12))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (48, 218, 301, 85))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=218",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=85",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عبد",
                    normalize("NFC", "https://www.arabicacademy.gov.eg/ar/محرك-البحث/تَعَبَّد?perfect_search=true"),
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_085":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 13))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (7, 219, 333, 117))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=117",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/أصل",
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_062":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 13))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (14, 219, 333, 117))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=117",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جرب",
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_056":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 13))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (24, 219, 333, 117))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=117",
                    "https://sina.birzeit.edu/qabas/lemma/202005046",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/علم",
                ])
            elif entry["id"] in {"ind_adjective_cognition_20261025_037", "ind_adjective_context_20261025_119"}:
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 13))
                optical = entry["id"].endswith("_037")
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (35 if optical else 36, 219, 333, 117))
                expected_sources = [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=117",
                ]
                if optical:
                    expected_sources.extend(["https://www.arabicacademy.gov.eg/ar/محرك-البحث/الرؤية",
                                             "https://khzanah.com/books/9579?pageIndex=492"])
                else:
                    expected_sources.append("https://www.arabicacademy.gov.eg/ar/محرك-البحث/اسْتَعْمَلَ?exact_search=true")
                    self.assertEqual(entry["source_provenance"]["printed_page"], 317)
                    expected_sources.extend("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root for root in ("عمل", "خدم", "جدد"))
                self.assertEqual(entry["sources"], expected_sources)
            elif entry["id"] == "ind_adjective_context_20261025_073":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 14))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (28, 219, 355, 139))
                self.assertEqual(entry["source_provenance"]["printed_page"], 317)
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=139",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرر",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نقل",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثبت",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضرب",
                ])
            elif entry["id"] == "ind_adjective_material_20261025_082":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/نَاءَ?exact_search=true",
                    "https://lisan.digital/ar/kok/نيأ/sozluk/lisan",
                ])
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (364, 367, "left"))
                self.assertEqual(p["editorial_lemma_variant"], word)
                self.assertEqual(p["printed_headword"], normalize("NFC", "نَيِّئٌ"))
            elif entry["id"] == "ind_adjective_material_20261025_084":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 15))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (17, 219, 377, 161))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=161",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طرو",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طري",
                    "https://islamweb.net/ar/library/index.php?ID=5070&bk_no=122&idfrom=5062&idto=5062&page=bookcontents_ver3",
                    "https://quran.com/16/14",
                ])
            elif entry["id"] == "ind_adjective_material_20261025_087":
                ref, = entry["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 16))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (19, 219, 399, 183))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/جفف",
                    "https://sunnah.com/muslim:102",
                ])
            elif entry["id"] in {"ind_adjective_cognition_20261025_077", "ind_adjective_context_20261025_045"}:
                ref, = entry["book_references"]
                acceptable = entry["id"] == "ind_adjective_cognition_20261025_077"
                self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (4, 2, 16))
                self.assertEqual((textbook_position(ref), ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 (46 if acceptable else 43, 219, 399, 183))
                self.assertEqual(entry["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + ("قبل" if acceptable else "وفر"),
                ])
            elif entry["id"] == "ind_adjective_character_20261025_074":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["source_provenance"]["printed_page"], 66)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/بخل",
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_093":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["source_provenance"]["printed_page"], 68)
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/محرك-البحث/البسيط'])
            elif entry["id"] == "ind_adjective_material_20261025_062":
                self.assertEqual(entry["source_provenance"]["printed_page"], 73)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بيض",
                    "https://sina.birzeit.edu/qabas/lemma/202004603",
                    "https://sina.birzeit.edu/qabas/lemma/202004604",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_154":
                self.assertEqual(entry["source_provenance"]["printed_page"], 96)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثني"])
            elif entry["id"] == "ind_adjective_character_20261025_063":
                self.assertEqual(entry["source_provenance"]["printed_page"], 97)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثرثر"])
            elif entry["id"] == "ind_adjective_material_20261025_020":
                self.assertEqual(entry["source_provenance"]["printed_page"], 97)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثقل"])
            elif entry["id"] == "ind_adjective_character_20261025_027":
                self.assertEqual(entry["source_provenance"]["printed_page"], 101)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جبن"])
            elif entry["id"] == "ind_adjective_context_20261025_179":
                self.assertEqual(entry["source_provenance"]["printed_page"], 102)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جدد"])
            elif entry["id"] == "ind_adjective_character_20261025_028":
                self.assertEqual(entry["source_provenance"]["printed_page"], 104)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جرؤ"])
            elif entry["id"] == "ind_adjective_material_20261025_071":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (110, 114))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حدد"])
            elif entry["id"] == "ind_adjective_context_20261025_178":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (114, 118))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حدث', 'https://quran.com/4/87'])
            elif entry["id"] == "ind_adjective_character_20261025_035":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (123, 127))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حلم', 'https://quran.com/2/225', 'https://quran.com/5/101'])
            elif entry["id"] == "ind_adjective_character_20261025_011":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (128, 132))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خون",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura8-aya58.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura40-aya19.html",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/أمن",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_032":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (128, 132))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خصص",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عمم",
                ])
            elif entry["id"] == "ind_adjective_material_20261025_005":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (132, 136))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/خشن",
                    "https://tafsir.app/lisan/خشن",
                ])
            elif entry["id"] == "ind_adjective_material_20261025_021":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (134, 138))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/خفف", "https://quran.com/7/189"])
            elif entry["id"] == "ind_adjective_cognition_20261025_004":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (142, 146))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دقق"])
            elif entry["id"] == "ind_adjective_cognition_20261025_058":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (146, 150, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ذات"])
            elif entry["id"] == "ind_adjective_material_20261025_086":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (156, 160, "left"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/رطب",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura6-aya59.html",
                    "https://samih-atef-elzein.com/BookDetails.aspx?Bookid=25&Counter=13&Edition=10&SubBook=191",
                ])
            elif entry["id"] == "ind_adjective_character_20261025_044":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (159, 163))
                self.assertEqual(entry["sources"], [
                    'https://www.arabicacademy.gov.eg/ar/search_engine/roots/رقق',
                    'https://www.arabicacademy.gov.eg/ar/محرك-البحث/%D8%A7%D9%84%D8%B1%D9%91%D9%8E%D9%82%D9%90%D9%8A%D9%82%D9%8F?exact_search=true',
                    'https://www.islamweb.net/ar/library/content/122/3247/رقق',
                    'https://dorar.net/h/3gyLfu1P/osoul',
                    'https://sunnah.com/bukhari:6452',
                    'https://sunnah.com/bukhari:3754',
                ])
            elif entry["id"] == "ind_adjective_material_20261025_042":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (164, 168, "left"))
                self.assertEqual(p["cross_reference"], "زَهَا")
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زهو",
                    "https://www.arabdict.com/ar/عربي-عربي/زاه",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_079":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (164, 168, "right"))
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/زيد"])
            elif entry["id"] == "ind_adjective_character_20261025_075":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (175, 179, "left"))
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سخو",
                    "https://www.islamweb.net/ar/library/content/122/3755/سخا",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_014":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (195, 199, "right"))
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/شهر"])
            elif entry["id"] == "ind_adjective_character_20261025_091":
                self.assertEqual(entry["source_provenance"]["printed_page"], 197)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/صرم",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura68-aya22.html",
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_046":
                self.assertEqual(entry["source_provenance"]["printed_page"], 201)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/صرح"])
            elif entry["id"] == "ind_adjective_material_20261025_001":
                self.assertEqual(entry["source_provenance"]["printed_page"], 203)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/صلب"])
            elif entry["id"] == "ind_adjective_context_20261025_092":
                self.assertEqual(entry["source_provenance"]["printed_page"], 204)
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/صنع"])
            elif entry["id"] == "ind_adjective_material_20261025_018":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"]), (209, 213))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضعف",
                    "https://quran.ksu.edu.sa/tafseer/baghawy/sura4-aya28.html",
                    "https://sunnah.com/muslim:2664",
                ])
            elif entry["id"] == "ind_adjective_character_20261025_072":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (218, 222, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طمع"])
            elif entry["id"] == "ind_adjective_context_20261025_008":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (223, 228, "76:27"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/عجل",
                    "https://quran.com/76/27",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_165":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (225, 230, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/علم"])
            elif entry["id"] == "ind_adjective_cognition_20261025_056":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (237, 242, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/علم"])
            elif entry["id"] == "ind_adjective_character_20261025_093":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]),
                                 (239, 244, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عند"])
            elif entry["id"] == "ind_adjective_cognition_20261025_002":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (243, 248, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غمض"])
            elif entry["id"] == "ind_adjective_context_20261025_148":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (246, 251, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/غرب'])
            elif entry["id"] == "ind_adjective_character_20261025_043":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (259, 264, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فظظ', 'https://quran.com/3/159'])
            elif entry["id"] == "ind_adjective_character_20261025_045":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (249, 254, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غلظ",
                                                    "https://quran.com/3/159"])
            elif entry["id"] == "ind_adjective_material_20261025_090":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"], p["print_continuation_column"]), (263, 268, "right", "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبل", "https://quran.com/40/3"])
            elif entry["id"] == "ind_adjective_context_20261025_004":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (264, 269, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدم'])
            elif entry["id"] == "ind_adjective_context_20261025_177":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (268, 273, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قدم', 'https://quran.com/36/39'])
            elif entry["id"] == "ind_adjective_material_20261025_019":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (277, 282, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قوي", "https://quran.com/42/19", "https://sunnah.com/muslim:2664"])
            elif entry["id"] in {"ind_adjective_character_20261025_062", "ind_adjective_material_20261025_022"}:
                p = entry["source_provenance"]
                root, column = ("كتم", "right") if entry["id"].endswith("_062") else ("كثف", "left")
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (281, 286, column))
                self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}"])
            elif entry["id"] == "ind_adjective_character_20261025_016":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (284, 289, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كسل'])
            elif entry["id"] == "ind_adjective_material_20261025_035":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (290, 295, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لمع"])
            elif entry["id"] == "ind_adjective_character_20261025_042":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (292, 296, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/لطف', 'https://quran.com/67/14'])
            elif entry["id"] == "ind_adjective_cognition_20261025_025":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (293, 297, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/لغو'])
            elif entry["id"] == "ind_adjective_material_20261025_002":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (296, 299, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لين"])
            elif entry["id"] == "ind_adjective_material_20261025_066":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (298, 301, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ميل"])
            elif entry["id"] in {"ind_adjective_context_20261025_006",
                                  "ind_adjective_context_20261025_007",
                                  "ind_adjective_cognition_20261025_003"}:
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (301, 304, "left"))
                roots = {"ind_adjective_context_20261025_006": "بكر",
                         "ind_adjective_context_20261025_007": "أخر",
                         "ind_adjective_cognition_20261025_003": "بهم"}
                self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{roots[entry['id']]}"])
            elif entry["id"] in {"ind_adjective_cognition_20261025_082", "ind_adjective_context_20261025_028",
                                  "ind_adjective_character_20261025_007", "ind_adjective_context_20261025_067",
                                  "ind_adjective_character_20261025_102"}:
                provenance = entry["source_provenance"]
                affluent = entry["id"] == "ind_adjective_character_20261025_102"
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]),
                                 (302, 305, "left" if affluent else "right"))
                roots = {"ind_adjective_cognition_20261025_082": "تيح", "ind_adjective_context_20261025_028": "تبع",
                         "ind_adjective_character_20261025_007": "حيز", "ind_adjective_context_20261025_067": "خصص",
                         "ind_adjective_character_20261025_102": "ترف"}
                sources = [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{roots[entry['id']]}"]
                if affluent:
                    sources.append("https://quran.com/17/16")
                self.assertEqual(entry["sources"], sources)
            elif entry["id"] == "ind_adjective_context_20261025_068":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]),
                                 (303, 306, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدد"])
            elif entry["id"] in {"ind_adjective_character_20261025_100",
                                  "ind_adjective_context_20261025_064",
                                  "ind_adjective_context_20261025_074"}:
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]),
                                 (303, 306, "left"))
                root, secondary = {
                    "ind_adjective_character_20261025_100": ("كلف", ["https://quran.com/38/86"]),
                    "ind_adjective_context_20261025_064": ("قدم", ["https://sina.birzeit.edu/qabas/lemma/202003141"]),
                    "ind_adjective_context_20261025_074": ("قلب", []),
                }[entry["id"]]
                self.assertEqual(entry["sources"], [f"https://www.arabicacademy.gov.eg/ar/search_engine/roots/{root}", *secondary])
            elif entry["id"] == "ind_adjective_character_20261025_029":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]),
                                 (304, 307, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/هور"])
            elif entry["id"] == "ind_adjective_character_20261025_001":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (304, 307, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/وضع'])
            elif entry["id"] == "ind_adjective_context_20261025_024":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (304, 307, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/وقع'])
            elif entry["id"] == "ind_adjective_material_20261025_017":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (304, 307, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/متن', 'https://quran.com/51/58'])
            elif entry["id"] == "ind_adjective_character_20261025_015":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (305, 308, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جهد"])
            elif entry["id"] == "ind_adjective_character_20261025_019":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (305, 308, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جدد"])
            elif entry["id"] == "ind_adjective_cognition_20261025_089":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (306, 309, "right_top"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جهل"])
            elif entry["id"] == "ind_adjective_cognition_20261025_059":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (306, 309, "left_tail"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حيد'])
            elif entry["id"] == "ind_adjective_character_20261025_068":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (307, 310, "right_top"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرم'])
            elif entry["id"] == "ind_adjective_cognition_20261025_066":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (307, 310, "right_top"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمل'])
            elif entry["id"] == "ind_adjective_material_20261025_097":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (308, 311, "right_top"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حكم', 'https://quran.com/3/7'])
            elif entry["id"] == "ind_adjective_context_20261025_162":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (308, 311, "right_top"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حلل'])
            elif entry["id"] == "ind_adjective_cognition_20261025_009":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (309, 312, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قصر'])
            elif entry["id"] == "ind_adjective_context_20261025_124":
                provenance = entry["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (309, 312, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/خصص'])
            elif entry["id"] in {
                "ind_adjective_material_20261025_060",
                "ind_adjective_character_20261025_048",
                "ind_adjective_context_20261025_061",
            }:
                provenance = entry["source_provenance"]
                expected = {
                    "ind_adjective_material_20261025_060": ("right_top", ["ربع"]),
                    "ind_adjective_character_20261025_048": ("right_tail", ["مرح"]),
                    "ind_adjective_context_20261025_061": ("right_tail", ["رفع", "خفض"]),
                }
                segment, roots = expected[entry["id"]]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_segment"]), (313, 316, segment))
                sources = ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + root for root in roots]
                if segment == "right_top":
                    sources += ["https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/تعريف-المربع"]
                self.assertEqual(entry["sources"], sources)
            elif entry["id"] == "ind_adjective_context_20261025_036":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (315, 318, "left"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زحم",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كظظ",
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_074":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (317, 320, "right"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حول",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/مكن",
                ])
            elif entry["id"] == "ind_adjective_context_20261025_190":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (317, 320, "right"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/روح",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/تعب",
                ])
            elif entry["id"] in {"ind_adjective_context_20261025_159", "ind_adjective_material_20261025_049"}:
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (317, 320, "left"))
                academy = "https://www.arabicacademy.gov.eg/ar/search_engine/roots/"
                roots = ([academy + "قلل", academy + "تبع", academy + "عمر"]
                         if entry["id"].endswith("_159") else
                         [academy + "قوم", "https://quran.ksu.edu.sa/tafseer/tabary/sura1-aya6.html", academy + "عوج"])
                self.assertEqual(entry["sources"], roots)
            elif entry["id"] == "ind_adjective_context_20261025_086":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (320, 323, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/شرك"])
            elif entry["id"] == "ind_adjective_context_20261025_102":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (320, 323, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/شرع", "https://almustashar.ksaa.gov.sa/bank/56"])
            elif entry["id"] == "ind_adjective_context_20261025_149":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (325, 328, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عود"])
            elif entry["id"] == "ind_adjective_character_20261025_041":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (326, 329, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/عدل"])
            elif entry["id"] == "ind_adjective_cognition_20261025_088":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (327, 330, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/عرف', 'https://quran.ksu.edu.sa/tafseer/tabary/sura3-aya104.html', 'https://quran.ksu.edu.sa/tafseer/tabary/sura3-aya114.html', 'https://quran.ksu.edu.sa/tafseer/tabary/sura9-aya71.html'])
            elif entry["id"] == "ind_adjective_context_20261025_112":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (327, 330, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/علق"])
            elif entry["id"] == "ind_adjective_character_20261025_078":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (329, 332, "right"))
                self.assertEqual(word, "مَغْرُورٌ")
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/غرر"])
            elif entry["id"] == "ind_adjective_material_20261025_091":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (331, 334, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قوم"])
            elif entry["id"] == "ind_adjective_cognition_20261025_077":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (331, 334, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبل"])
            elif entry["id"] == "ind_adjective_cognition_20261025_038":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (331, 334, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرأ"])
            elif entry["id"] == "ind_adjective_context_20261025_141":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (332, 335, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قصد"])
            elif entry["id"] == "ind_adjective_context_20261025_129":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (337, 340, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/لوث"])
            elif entry["id"] == "ind_adjective_material_20261025_012":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (338, 341, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مدد", "https://quran.com/74/12"])
            elif entry["id"] == "ind_adjective_cognition_20261025_094":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (338, 341, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ملل"])
            elif entry["id"] == "ind_adjective_context_20261025_117":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (338, 341, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ملك", "https://babelmadina.com/livre/s_sira/483"])
            elif entry["id"] == "ind_adjective_context_20261025_183":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (340, 343, "right"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura54-aya7.html",
                ])
            elif entry["id"] == "ind_adjective_cognition_20261025_035":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (341, 344, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نطق"])
            elif entry["id"] == "ind_adjective_character_20261025_020":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/همل",
                ])
                self.assertEqual(entry["source_provenance"]["printed_page"], 343)
            elif entry["id"] == "ind_adjective_character_20261025_066":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/هذب",
                ])
                self.assertEqual(entry["source_provenance"]["printed_page"], 343)
            elif entry["id"] == "ind_adjective_cognition_20261025_014":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وجز"])
                self.assertEqual(entry["source_provenance"]["printed_page"], 345)
            elif entry["id"] == "ind_adjective_character_20261025_017":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشط", "https://www.arabdict.com/ar/عربي-عربي/نشيط"])
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (356, 359, "left"))
            elif entry["id"] == "ind_adjective_cognition_20261025_091":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ندر"])
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (349, 352, "right"))
            elif entry["id"] == "ind_adjective_context_20261025_078":
                self.assertEqual(entry["book_references"], [])
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نقص"])
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (350, 353, "left"))
            elif entry["id"] == "ind_adjective_context_20261025_130":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (361, 364, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نقو"])
            else:
                self.assertEqual(entry["sources"], [], word)
            arabic_content = [word, entry["meaning_ar"], entry["usage_note_ar"]]
            for name in ("grammar", "collocations", "examples_ar", "additional_meanings_ar", "synonyms", "antonyms"):
                arabic_content += entry[name]
            self.assertIsNone(INVALID.search(" ".join(arabic_content)), word)

        merged = {e["arabic"] for e in load_corpus()["entries"]}
        self.assertTrue({e["arabic"] for e in all_cards}.issubset(merged))


if __name__ == "__main__":
    unittest.main()
