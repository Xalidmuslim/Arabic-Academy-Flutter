"""Structural acceptance tests for new independently written Arabic–Arabic dictionary data.

These articles are not claimed to be a verbatim or verified Bayna Yadayk
book glossary. Tests check integration, not full linguistic correctness.
"""
import json
import re
import unittest
import unicodedata

from validate_dictionary import ROOT, load_corpus

DOMAINS = (
    "software_networks", "health_anatomy", "law_civics", "finance_accounting",
    "geology_climate", "manufacturing", "communication_media", "mathematics_science",
)
CHUNKS = [f"assets/data/entries_editorial_{name}_20261027.json" for name in DOMAINS]
DIACRITICS = re.compile(r"[\u064b-\u0652]")
BAD_SCRIPTS = re.compile(r"[A-Za-zА-Яа-яЁё]")


class EightDomainEditorialBatchTests(unittest.TestCase):
    def test_800_or_more_independent_cards_have_lexical_fields(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text(encoding="utf-8"))
        entries = []
        for path in CHUNKS:
            self.assertIn(path, manifest["files"], path)
            doc = json.loads((ROOT / path).read_text(encoding="utf-8"))
            self.assertEqual(doc["schema_version"], 3, path)
            self.assertEqual(doc["source_status"], "original_independent_arabic_lexicon_not_textbook_collated", path)
            self.assertGreaterEqual(len(doc["entries"]), 95, path)
            entries.extend(doc["entries"])
        self.assertGreaterEqual(len(entries), 800)
        self.assertEqual(len(entries), len({e["id"] for e in entries}))
        self.assertEqual(len(entries), len({e["arabic"] for e in entries}))
        corpus_words = {item["arabic"] for item in load_corpus()["entries"]}
        for entry in entries:
            word = entry["arabic"]
            self.assertIn(word, corpus_words)
            self.assertTrue(DIACRITICS.search(word), word)
            self.assertGreaterEqual(len(entry["meaning_ar"]), 25, word)
            self.assertGreaterEqual(len(entry["usage_note_ar"]), 18, word)
            self.assertTrue(entry["grammar"], word)
            self.assertTrue(entry["collocations"], word)
            self.assertTrue(entry["examples_ar"], word)
            self.assertEqual(entry["book_references"], [], word)
            if entry["id"] == "editorial_health_anatomy_20261027_100":
                self.assertEqual(entry["source_provenance"]["printed_page"], 69, word)
                self.assertEqual(len(entry["sources"]), 2, word)
            elif entry["id"] == "editorial_health_anatomy_20261027_181":
                self.assertEqual(entry["source_provenance"]["printed_page"], 78, word)
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/حصن",
                    "https://www.who.int/ar/health-topics/vaccines-and-immunization",
                ])
            elif entry["id"] == "editorial_health_anatomy_20261027_109":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (114, 118))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حدق"])
            elif entry["id"] == "editorial_health_anatomy_20261027_127":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (124, 128))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/حمم', 'https://www.islamarchive.cc/maagem?search=حميا'])
            elif entry["id"] == "editorial_law_civics_20261027_001":
                self.assertEqual((entry["source_provenance"]["printed_page"], entry["source_provenance"]["pdf_page"]), (141, 145))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/الدستور"])
            elif entry["id"] == "editorial_health_anatomy_20261027_041":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (166, 170, "11:106; 25:12"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/زفر",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura11-aya106.html",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura25-aya12.html",
                    "https://openstax.org/books/anatomy-and-physiology-2e/pages/22-4-gas-exchange",
                ])
            elif entry["id"] == "editorial_geology_climate_20261027_019":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (167, 171, "99:1; 33:11"))
                self.assertEqual(entry["sources"], [
                    'https://www.arabicacademy.gov.eg/ar/search_engine/roots/زلزل',
                    'https://quran.com/az-zalzalah/1',
                    'https://quran.com/al-ahzab/11',
                    'https://www.usgs.gov/programs/earthquake-hazards/science-earthquakes',
                    'https://islamweb.net/ar/library/content/122/3553/زلل',
                ])
            elif entry["id"] == "editorial_health_anatomy_20261027_050":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (214, 218, "left"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/طحل",
                    "https://medlineplus.gov/spleendiseases.html",
                    unicodedata.normalize("NFC", "https://www.arabicacademy.gov.eg/ar/محرك-البحث/الطِّحَالُ"),
                ])
            elif entry["id"] == "editorial_health_anatomy_20261027_090":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (247, 252, "left"))
                self.assertEqual(entry["arabic"], unicodedata.normalize("NFC", "غُضْرُوفٌ"))
                self.assertEqual(p["corrected_legacy_headword"], unicodedata.normalize("NFC", "غَضْرُوفٌ"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/محرك-البحث/الغضروف",
                                                    "https://ziydia.com/book/503/page/5954"])
            elif entry["id"] == "editorial_health_anatomy_20261027_095":
                p = entry["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (259, 264, "right"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/فقر', 'https://wiki.dorar-aliraq.net/lisan-alarab/فقر'])
            elif entry["id"] == "editorial_health_anatomy_20261027_022":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (274, 279, "right"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قلب", "https://quran.com/26/89"])
            elif entry["id"] == "editorial_health_anatomy_20261027_058":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (279, 284, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/كبد", "https://sunnah.com/bukhari:2363", "https://www.ncbi.nlm.nih.gov/books/NBK500014/"])
            elif entry["id"] == "editorial_health_anatomy_20261027_063":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (286, 291, "left"))
                self.assertEqual(entry["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/كلي', 'https://www.arabicacademy.gov.eg/ar/محرك-البحث/الكُلْيَةُ', 'https://www.niddk.nih.gov/health-information/kidney-disease/kidneys-how-they-work'])
            elif entry["id"] == "editorial_law_civics_20261027_046":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (310, 313, "left"))
                self.assertEqual(entry["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/دعو"])
            elif entry["id"] == "editorial_health_anatomy_20261027_054":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (326, 329, "left"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/معد",
                    "https://ibnalqayim.net/read/zad-al-maad/2420",
                    "https://www.islamweb.net/ar/fatwa/7372/",
                    "https://www.niddk.nih.gov/health-information/digestive-diseases/digestive-system-how-it-works",
                ])
            elif entry["id"] == "editorial_health_anatomy_20261027_029":
                source = entry["source_provenance"]
                self.assertEqual((source["printed_page"], source["pdf_page"], source["print_column"]), (377, 380, "left"))
                self.assertEqual(entry["sources"], [
                    "https://www.arabicacademy.gov.eg/ar/search_engine/roots/ورد",
                    "https://quran.ksu.edu.sa/tafseer/tabary/sura50-aya16.html",
                ])
            else:
                self.assertEqual(entry["sources"], [], word)
            for field in ("additional_meanings_ar", "grammar", "collocations", "examples_ar", "synonyms", "antonyms"):
                self.assertIsInstance(entry[field], list, (word, field))
            parts = [word, entry["meaning_ar"], entry["usage_note_ar"]]
            parts.extend(x for field in ("additional_meanings_ar", "grammar", "collocations", "examples_ar", "synonyms", "antonyms") for x in entry[field])
            self.assertFalse(BAD_SCRIPTS.search(" ".join(parts)), word)


if __name__ == "__main__":
    unittest.main()
