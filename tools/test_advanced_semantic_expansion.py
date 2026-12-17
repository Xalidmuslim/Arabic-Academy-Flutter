"""Verify independently authored advanced batches before publication."""
import json
import unittest
from validate_dictionary import ROOT, load_corpus

FILES = [
    "assets/data/entries_advanced_reasoning_20261025.json",
    "assets/data/entries_advanced_expression_20261025.json",
]

class AdvancedSemanticExpansionTests(unittest.TestCase):
    def test_advanced_semantics_are_explanatory_and_unattributed(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text(encoding="utf-8"))
        names = []
        ids = []
        meaningful_additional = 0
        for path in FILES:
            self.assertIn(path, manifest["files"])
            data = json.loads((ROOT / path).read_text(encoding="utf-8"))
            self.assertEqual(data["source_status"], "original_editorial_not_book_collated")
            self.assertGreaterEqual(len(data["entries"]), 30)
            for e in data["entries"]:
                names.append(e["arabic"])
                ids.append(e["id"])
                self.assertEqual(e.get("book_references"), [])
                if e["id"] == "editorial_reasoning_20261025_018":
                    self.assertIn("https://sina.birzeit.edu/qabas/lemma/202000786", e["sources"])
                    self.assertEqual(e["source_provenance"]["printed_page"], 42)
                elif e["id"] == "editorial_reasoning_20261025_009":
                    self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/ثني"])
                    self.assertEqual(e["source_provenance"]["printed_page"], 44)
                elif e["id"] == "editorial_expression_20261025_002":
                    self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/قبس"])
                    self.assertEqual(e["source_provenance"]["printed_page"], 53)
                elif e["id"] == "l4independent_20261025_b_038":
                    self.assertEqual(e["source_provenance"]["printed_page"], 62)
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/كشف", e["sources"])
                elif e["id"] == "editorial_expression_20261025_011":
                    self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/حشي"])
                    self.assertEqual(e["source_provenance"]["printed_page"], 111)
                    self.assertEqual(e["source_provenance"]["pdf_page"], 115)
                elif e["id"] == "editorial_expression_20261025_012":
                    provenance = e["source_provenance"]
                    self.assertEqual((provenance["printed_page"], provenance["pdf_page"], provenance["print_column"]), (304, 307, "right"))
                    self.assertEqual(e["sources"], ['https://www.arabicacademy.gov.eg/ar/search_engine/roots/متن', 'https://www.arabicacademy.gov.eg/ar/محرك-البحث/معجم/dic-19/المتن'])
                elif e["id"] == "editorial_reasoning_20261025_025":
                    self.assertEqual(e["sources"], ["https://www.arabicacademy.gov.eg/ar/search_engine/roots/وضع"])
                    self.assertEqual(e["source_provenance"]["printed_page"], 346)
                else:
                    self.assertEqual(e.get("sources"), [])
                self.assertGreaterEqual(len(e["meaning_ar"]), 35, e["arabic"])
                self.assertTrue(e["grammar"])
                self.assertTrue(e["collocations"])
                self.assertTrue(e["examples_ar"])
                self.assertGreater(len(e["usage_note_ar"]), 20, e["arabic"])
                for field in ("synonyms","antonyms","additional_meanings_ar"):
                    self.assertIsInstance(e[field], list)
                meaningful_additional += bool(e["additional_meanings_ar"])
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(names), len(set(names)))
        self.assertGreaterEqual(meaningful_additional, 7)
        self.assertGreaterEqual(len(load_corpus()["entries"]), 1979)

if __name__ == "__main__":
    unittest.main()
