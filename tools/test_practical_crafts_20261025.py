"""Structural guard for original craft, repair and safety vocabulary."""
import json
import re
import unittest

from validate_dictionary import ROOT, load_corpus

CHUNK = "assets/data/entries_practical_crafts_20261025.json"


class PracticalCraftCorpusTests(unittest.TestCase):
    def test_practical_cards_remain_original_and_complete(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text(encoding="utf-8"))
        self.assertIn(CHUNK, manifest["files"])
        data = json.loads((ROOT / CHUNK).read_text(encoding="utf-8"))
        self.assertEqual(data["source_status"], "independent_practical_lexicon_not_book_collated")
        entries = data["entries"]
        self.assertGreaterEqual(len(entries), 75)
        self.assertEqual(len({item["id"] for item in entries}), len(entries))
        self.assertEqual(len({item["arabic"] for item in entries}), len(entries))
        extra = 0
        verbs = 0
        for item in entries:
            self.assertTrue(re.search(r"[\u064b-\u0652]", item["arabic"]), item["arabic"])
            self.assertGreater(len(item["meaning_ar"]), 39, item["arabic"])
            self.assertGreater(len(item["usage_note_ar"]), 19, item["arabic"])
            self.assertTrue(item["grammar"], item["arabic"])
            self.assertTrue(item["collocations"], item["arabic"])
            self.assertTrue(item["examples_ar"], item["arabic"])
            if item["id"] == "editorial_crafts_20261025_046":
                ref, = item["book_references"]
                self.assertEqual((ref["book"], ref["part"], ref["chapter"],
                                  ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                  ref["pdf_lesson_page"], ref["source_type"]),
                                 (4, 1, 8, 20, 219, 187, "print_textbook_index_position"))
            else:
                self.assertEqual(item["book_references"], [], item["arabic"])
            if item["id"] == "editorial_crafts_20261025_046":
                self.assertEqual(item["sources"], [
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=219",
                    "https://archive.org/download/lis_ln13/lisanerab_ln1304_1.pdf#page=187",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حذر",
                    "https://quran.ksu.edu.sa/tafseer/katheer/sura3-aya28.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura3-aya30.html",
                ])
            elif item["id"] == "editorial_crafts_20261025_002":
                provenance = item["source_provenance"]
                self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (377, 380, "right"))
                self.assertEqual(item["sources"], [
                    "https://www.arabicterminology.com/content/وَرْشَة-مفرد",
                    "https://almustashar.ksaa.gov.sa/bank/6862",
                ])
                self.assertEqual(item["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
            elif item["id"] == "editorial_crafts_20261025_060":
                self.assertEqual(item["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لصق",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/فصل",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/فرق",
                ])
                self.assertEqual(item["source_provenance"]["printed_page"], 55)
            elif item["id"] == "editorial_crafts_20261025_063":
                self.assertEqual(item["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/لوي",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/قوم",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/يسر",
                    "https://www.mayoclinic.org/ar/diseases-conditions/sprains/symptoms-causes/syc-20377938",
                ])
                self.assertEqual(item["source_provenance"]["printed_page"], 56)
                self.assertEqual(item["example_evidence"].count("printed_source_example"), 2)
            elif item["id"] == "editorial_crafts_20261025_020":
                self.assertEqual(item["source_provenance"]["printed_page"], 72)
                self.assertEqual(item["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/بلط",
                    "https://tafsir.app/lisan/بلط",
                ])
            elif item["id"] == "editorial_crafts_20261025_033":
                self.assertEqual(item["source_provenance"]["printed_page"], 76)
                self.assertEqual(item["source_provenance"]["pdf_page"], 80)
                self.assertEqual(item["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثبت",
                ])
            elif item["id"] == "editorial_crafts_20261025_066":
                self.assertEqual(item["source_provenance"]["printed_page"], 88)
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كلف"])
            elif item["id"] == "editorial_crafts_20261025_072":
                self.assertEqual(item["source_provenance"]["printed_page"], 97)
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثقب"])
            elif item["id"] == "editorial_crafts_20261025_070":
                self.assertEqual((item["source_provenance"]["printed_page"], item["source_provenance"]["pdf_page"]), (111, 115))
                self.assertEqual(item["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حفف",
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حوف",
                    "https://almustashar.ksaa.gov.sa/bank/7373",
                ])
            elif item["id"] == "editorial_crafts_20261025_001":
                self.assertEqual((item["source_provenance"]["printed_page"], item["source_provenance"]["pdf_page"]), (116, 120))
                self.assertEqual(item["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حرف'])
            elif item["id"] == "editorial_crafts_20261025_049":
                self.assertEqual((item["source_provenance"]["printed_page"], item["source_provenance"]["pdf_page"]), (159, 163))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ركب"])
            elif item["id"] == "editorial_crafts_20261025_057":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["example_continuation_printed_page"]),
                                 (184, 188, 185))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سوي"])
            elif item["id"] == "editorial_crafts_20261025_071":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"]), (193, 197))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/شقق"])
            elif item["id"] == "editorial_crafts_20261025_056":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"]), (198, 202))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/صون"])
            elif item["id"] == "editorial_crafts_20261025_054":
                self.assertEqual(item["source_provenance"]["printed_page"], 203)
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/صقل"])
            elif item["id"] == "editorial_crafts_20261025_064":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (254, 259, "right"))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/فحص"])
            elif item["id"] == "editorial_crafts_20261025_045":
                source = item["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (315, 318, "right"))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/مرن"])
            elif item["id"] == "editorial_crafts_20261025_024":
                source = item["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (316, 319, "right"))
                self.assertEqual(item["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/زلج', 'https://www.arabicacademy.gov.eg/ar/محرك-البحث/Bolt', 'https://www.arabicacademy.gov.eg/ar/search_engine/roots/ترباس'])
            elif item["id"] == "editorial_crafts_20261025_010":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (319, 322, "right"))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سطر"])
            elif item["id"] == "editorial_crafts_20261025_004":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (319, 322, "left"))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/سمر"])
            elif item["id"] == "editorial_crafts_20261025_003":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (324, 327, "right"))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/طرق"])
            elif item["id"] == "editorial_crafts_20261025_016":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (326, 329, "left"))
                self.assertEqual(item["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/عجن'])
            elif item["id"] == "editorial_crafts_20261025_023":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (330, 333, "right"))
                self.assertEqual(item["arabic"], "مِفْصَلٌ")
                self.assertEqual(item["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/فصل",
                    "https://www.arabdict.com/en/عربي-عربي/مفصلات",
                ])
            elif item["id"] == "editorial_crafts_20261025_038":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (330, 333, "left"))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قول"])
            elif item["id"] == "editorial_crafts_20261025_068":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (356, 359, "right"))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر"])
            elif item["id"] == "editorial_crafts_20261025_006":
                p = item["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (341, 344, "right"))
                self.assertEqual(item["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/نشر"])
            else:
                self.assertEqual(item["sources"], [], item["arabic"])
            self.assertEqual(item["editorial_level_hint"], 4)
            for key in ("synonyms", "antonyms", "additional_meanings_ar"):
                self.assertIsInstance(item[key], list)
            arabic_fields = [item["arabic"], item["meaning_ar"], item["usage_note_ar"]]
            for key in ("grammar", "collocations", "examples_ar", "additional_meanings_ar"):
                arabic_fields.extend(item[key])
            self.assertFalse(re.search(r"[A-Za-zА-Яа-яЁё]", " ".join(arabic_fields)), item["arabic"])
            extra += bool(item["additional_meanings_ar"])
            verbs += any(v.startswith("فِعْلٌ") for v in item["grammar"])
        self.assertGreaterEqual(extra, 15)
        self.assertGreaterEqual(verbs, 10)
        indexed = {entry["arabic"] for entry in load_corpus()["entries"]}
        self.assertTrue({entry["arabic"] for entry in entries}.issubset(indexed))

if __name__ == "__main__":
    unittest.main()
