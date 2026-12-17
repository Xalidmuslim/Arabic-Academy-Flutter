"""Quality gate for original advanced astronomy and space-science articles."""
import json
import re
import unittest
from validate_dictionary import ROOT, load_corpus

CHUNK = "assets/data/entries_advanced_astronomy_20261025.json"

class AdvancedAstronomyCorpusTests(unittest.TestCase):
    def test_provenance_and_full_arabic_cards(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text(encoding="utf8"))
        self.assertIn(CHUNK, manifest["files"])
        data = json.loads((ROOT / CHUNK).read_text(encoding="utf8"))
        self.assertEqual(data["source_status"], "independent_advanced_explanations_not_collated")
        entries = data["entries"]
        self.assertGreaterEqual(len(entries), 45)
        self.assertEqual(len({e["id"] for e in entries}), len(entries))
        self.assertEqual(len({e["arabic"] for e in entries}), len(entries))
        multi = 0
        for e in entries:
            if e["id"] == "editorial_astronomy_20261025_064":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 3, 47))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (5, 228, 63, 91))
            elif e["id"] == "editorial_astronomy_20261025_001":
                ref, = e["book_references"]
                self.assertEqual(ref["source_type"], "print_textbook_index_position")
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 5, 85))
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"], ref["pdf_lesson_page"]), (44, 229, 135))
            elif e["id"] == "editorial_astronomy_20261025_005":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (2, 2, 16, "print_textbook_index_position"))
                self.assertEqual((ref["printed_glossary_position"], ref["printed_lesson_page"], ref["pdf_lesson_page"]), (59, 411, 205))
            elif e["id"] == "editorial_astronomy_20261025_032":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]), (3, 1, 7, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                 ("تَكْبِيرٌ", 16, 174, 201))
                self.assertEqual((ref.get("printed_lesson_page"), ref.get("pdf_lesson_page")), (None, None))
            elif e["id"] == "editorial_astronomy_20261025_040":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (3, 1, 7, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"], ref["printed_glossary_page"],
                                  ref["pdf_glossary_page"], ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("سُرْعَةٌ", 22, 174, 201, 128, 154))
            elif e["id"] == "editorial_astronomy_20261025_063":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (4, 2, 13, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]),
                                 ("اكْتَشَفَ", 10, 435, 219, 333, 117))
            elif e["id"] == "editorial_astronomy_20261025_043":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["source_type"]),
                                 (4, 2, 13, "print_textbook_index_position"))
                self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                  ref["pdf_glossary_page"], ref["printed_lesson_page"],
                                  ref["pdf_lesson_page"]), ("كَوْن", 30, 219, 333, 117))
            elif e["id"] == "editorial_astronomy_20261025_059":
                ref, = e["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"]), (4, 2, 16, 26))
                self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                  ref["printed_lesson_page"], ref["pdf_lesson_page"]), (435, 219, 399, 183))
            else:
                self.assertEqual(e["book_references"], [], e["arabic"])
            if e["id"] == "editorial_astronomy_20261025_062":
                self.assertEqual(e["source_provenance"]["printed_page"], 39)
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/بعد"])
            elif e["id"] == "editorial_astronomy_20261025_064":
                self.assertTrue(e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 42)
            elif e["id"] == "editorial_astronomy_20261025_061":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/قرب", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 53)
            elif e["id"] == "editorial_astronomy_20261025_063":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/كشف", e["sources"])
                self.assertEqual(e["source_provenance"]["printed_page"], 54)
            elif e["id"] == "editorial_astronomy_20261025_001":
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=229",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1302_1.pdf#page=135",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/فلك",
                    "https://quran.com/21/33",
                ])
            elif e["id"] == "editorial_astronomy_20261025_005":
                self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/" + 'نجم', e["sources"])
            elif e["id"] == "editorial_astronomy_20261025_032":
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كبر",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بكر",
                ])
            elif e["id"] == "editorial_astronomy_20261025_040":
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=201",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1303_1.pdf#page=154",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/سرع",
                ])
            elif e["id"] == "editorial_astronomy_20261025_043":
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=117",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/الكون",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/كون",
                ])
            elif e["id"] == "editorial_astronomy_20261025_059":
                self.assertEqual(e["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_2.pdf#page=183",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/دور",
                ])
            elif e["id"] == "editorial_astronomy_20261025_016":
                self.assertEqual(e["source_provenance"]["printed_page"], 364)
                self.assertIn("https://science.nasa.gov/solar-system/meteors-meteorites/", e["sources"])
            elif e["id"] == "editorial_astronomy_20261025_022":
                self.assertEqual(e["book_references"], [])
                self.assertEqual(e["source_provenance"]["printed_page"], 66)
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بدر",
                    "https://www.arabicacademy.gov.eg/ar/محرك-البحث/البدر",
                ])
            elif e["id"] == "editorial_astronomy_20261025_009":
                self.assertEqual(e["source_provenance"]["printed_page"], 99)
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/جذب"])
            elif e["id"] == "editorial_astronomy_20261025_011":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (114, 118))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حجم'])
            elif e["id"] == "editorial_astronomy_20261025_058":
                self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (156, 160))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/رصد', 'https://www.arabicacademy.gov.eg/ar/search_engine/roots/سجل'])
            elif e["id"] == "editorial_astronomy_20261025_039":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"]), (210, 214))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ضوأ"])
            elif e["id"] == "editorial_astronomy_20261025_042":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["quran_reference"]), (213, 217, "2:286"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طوق",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura2-aya286.html",
                    "https://openstax.org/books/physics/pages/9-1-work-power-and-the-work-energy-theorem",
                ])
            elif e["id"] == "editorial_astronomy_20261025_034":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (220, 224, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طيف"])
            elif e["id"] == "editorial_astronomy_20261025_003":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (258, 263, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فضو"])
            elif e["id"] == "editorial_astronomy_20261025_012":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (273, 278, "right"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قطر"])
            elif e["id"] == "editorial_astronomy_20261025_020":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (275, 280, "left"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/قمر', 'https://quran.com/36/39', 'https://science.nasa.gov/moon/facts/'])
            elif e["id"] == "editorial_astronomy_20261025_010":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (281, 286, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كتل'])
            elif e["id"] == "editorial_astronomy_20261025_025":
                source = e["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (284, 289, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كسف', 'https://science.nasa.gov/eclipses/'])
            elif e["id"] == "editorial_astronomy_20261025_004":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (288, 293, "right"))
                self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كوكب', 'https://quran.com/24/35', 'https://science.nasa.gov/solar-system/planets/what-is-a-planet/'])
            elif e["id"] == "editorial_astronomy_20261025_027":
                self.assertEqual(e["source_provenance"]["printed_page"], 316)
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سوف"])
            elif e["id"] == "editorial_astronomy_20261025_052":
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["cross_reference"]), (366, 369, "هَبَطَ"))
                self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/هبط"])
            elif e["id"] == "editorial_astronomy_20261025_037":
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/موج",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura10-aya22.html",
                    "https://science.nasa.gov/ems/02_anatomy/",
                ])
                self.assertEqual(e["source_provenance"]["printed_page"], 345)
            elif e["id"] == "editorial_astronomy_20261025_021":
                prov = e["source_provenance"]
                self.assertEqual((prov["printed_page"], prov["pdf_page"], prov["quran_reference"]),
                                 (370, 373, "2:189"))
                self.assertEqual(e["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/هلل",
                    "https://www.islamweb.net/ar/library/content/122/8750/هلل",
                    "https://quran.com/2/189",
                ])
            else:
                self.assertEqual(e["sources"], [], e["arabic"])
            self.assertEqual(e["editorial_level_hint"], 4)
            self.assertGreater(len(e["meaning_ar"]), 37, e["arabic"])
            self.assertGreaterEqual(len(e["meaning_ar"].split()), 7, e["arabic"])
            self.assertTrue(e["grammar"], e["arabic"])
            self.assertTrue(e["collocations"], e["arabic"])
            self.assertTrue(e["examples_ar"], e["arabic"])
            self.assertGreater(len(e["usage_note_ar"]), 20, e["arabic"])
            self.assertFalse(re.search(r"[A-Za-zА-Яа-яЁё]", str(e["meaning_ar"])), e["arabic"])
            self.assertTrue(re.search(r"[\u064b-\u0652]", e["arabic"]), e["arabic"])
            for key in ("synonyms", "antonyms", "additional_meanings_ar"):
                self.assertIsInstance(e[key], list)
            multi += bool(e["additional_meanings_ar"])
        self.assertGreaterEqual(multi, 7)
        indexed = {e["arabic"] for e in load_corpus()["entries"]}
        self.assertTrue({e["arabic"] for e in entries}.issubset(indexed))

if __name__ == "__main__":
    unittest.main()
