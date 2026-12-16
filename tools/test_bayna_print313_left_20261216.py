import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
P = "entries_bayna_print313_left_20261216.json"

def entry(file, id):
    return next(x for x in json.loads((DATA / file).read_text())["entries"] if x["id"] == id)

class LeftColumn313Test(unittest.TestCase):
    def test_exact_vowels_and_quotation_boundaries(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{P}" in manifest["files"], P)
        verb = entry(P, "bayna_print313_left_20261216_1242")
        sender = entry(P, "bayna_print313_left_20261216_1243")
        sent = entry("entries_bayna_textbook_v2u11_20261210.json", "bayna_textbook_v2u11_054")
        self.assertEqual((verb["arabic"], sender["arabic"], sent["arabic"]), ("مَرِحَ", "مُرْسِلٌ", "مُرْسَلٌ"))
        self.assertIn("وَبِمَا كُنْتُمْ تَمْرَحُونَ", verb["examples_ar"])
        self.assertEqual(sent["source_provenance"]["quran_reference"], "7:75")
        self.assertEqual(verb["source_provenance"]["quran_reference"], "40:75")

    def test_existing_meanings_links_and_page_crossover(self):
        ill = entry("entries.json", "l1u8_023")
        illness = entry("entries.json", "l2u01_006")
        profit = entry("entries_level4_draft_03_04.json", "l4draft04_029")
        stage = entry("entries.json", "l1u8_009")
        for card in (ill, illness, profit, stage):
            pr = card["source_provenance"]
            self.assertEqual((pr["printed_page"], pr["pdf_page"], pr["print_column"]), (313, 316, "left"))
            self.assertEqual(len(card["examples_ar"]), len(card["example_evidence"]))
        self.assertEqual(illness["source_provenance"]["printed_example_continuation"], {"printed_page": 314, "pdf_page": 317})
        self.assertIn("اِنْتَشَرَتْ فِي هَذَا الْعَصْرِ أَمْرَاضٌ لَمْ يَعْرِفْهَا السَّابِقُونَ.", illness["examples_ar"])
        self.assertEqual(ill["source_provenance"]["quran_reference"], "26:80")
        self.assertIn("printed_hadith_lexicon_variant", ill["example_evidence"])
        self.assertIn("عَائِدٌ", profit["meaning_ar"])
        self.assertIn("مَرْفُوضٌ", " ".join(profit["synonyms"]))
