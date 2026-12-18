import json
import unittest
import unicodedata
from pathlib import Path


class BaynaPrintedWaslTest(unittest.TestCase):
    def test_printed_article_senses_and_legacy_links(self):
        root = Path(__file__).resolve().parents[1]
        manifest = json.loads((root / "assets/data/corpus_manifest.json").read_text())
        cards = {}
        for name in manifest["files"]:
            raw = json.loads((root / name).read_text())
            for row in raw if isinstance(raw, list) else raw["entries"]:
                cards[row["id"]] = row
        verb = cards["l2u04_041"]
        noun = cards["editorial_linguistics_20261025_026"]
        legacy = cards["l3u15_001"]
        self.assertEqual(verb["source_provenance"]["printed_page"], 379)
        self.assertEqual(verb["source_provenance"]["continued_on_printed_page"], 380)
        self.assertTrue(any(r.get("printed_lesson_page") == 376 for r in verb["book_references"]))
        self.assertIn(unicodedata.normalize("NFC", "وَصَلَ الْقِطَارُ إِلَى الْمَحَطَّةِ."), verb["examples_ar"])
        self.assertEqual(noun["source_provenance"]["printed_page"], 380)
        self.assertTrue(any("مَفْصِلٌ" in text for text in noun["additional_meanings_ar"]))
        self.assertIn(unicodedata.normalize("NFC", "قَطَعَ الْجَزَّارُ أَوْصَالَ الشَّاةِ."), noun["examples_ar"])
        self.assertEqual(legacy["source_provenance"]["quran_references"], ["4:12", "4:11"])
        self.assertTrue(any(r.get("printed_lesson_page") == 332 for r in legacy["book_references"]))
        for idx, title in [(1961, "وَصَمَ"), (1962, "وَصْمَةٌ")]:
            card = cards[f"bayna_print380_right_top_20261218_{idx}"]
            self.assertEqual(card["arabic"], unicodedata.normalize("NFC", title))
            self.assertEqual(card["source_provenance"]["pdf_page"], 383)
