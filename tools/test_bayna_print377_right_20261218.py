import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"
NEW = "entries_bayna_print377_right_20261218.json"

def records(file):
    data = json.loads((D / file).read_bytes())
    return data if isinstance(data, list) else data["entries"]

def item(file, ident):
    return next(r for r in records(file) if r["id"] == ident)

class Print377Right(unittest.TestCase):
    def test_restored_words_and_exact_coordinates(self):
        current = records(NEW)
        self.assertEqual([r["arabic"] for r in current], [unicodedata.normalize("NFC", s) for s in ["وَرْدٌ", "وَرَّطَ", "وَرْطَةٌ", "وَرِعَ", "وُرْقٌ", "وَرِكٌ"]])
        self.assertEqual([int(r["id"].rsplit("_", 1)[1]) for r in current], list(range(1926,1932)))
        for r in current:
            for layer in ("source_provenance", "visual_verification"):
                self.assertEqual(tuple(r[layer][k] for k in ("printed_page", "pdf_page", "print_column", "print_segment")), (377, 380, "right", "right"))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
            self.assertEqual(r["arabic"], unicodedata.normalize("NFC", r["arabic"]))
        self.assertEqual(current[0]["source_provenance"]["printed_plural"], "وُرُودٌ")
        self.assertEqual(current[3]["source_provenance"]["printed_present"], "يَوْرَعُ")
        self.assertEqual(current[4]["source_provenance"]["printed_cross_reference"], "أَوْرَقُ")

    def test_existing_ids_and_meanings_retained(self):
        arrival = item("entries_level3_11_12.json", "l3u11_027")
        self.assertEqual(arrival["book_reference"]["index"], 27)
        self.assertEqual(arrival["source_provenance"]["quran_reference"], "28:23")
        self.assertIn("وَرَدَ هَذَا الْمَثَلُ فِي كِتَابٍ قَدِيمٍ.", arrival["examples_ar"])
        self.assertTrue(any(s.endswith("يَسْقُونَ") for s in arrival["examples_ar"]))
        shop = item("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_002")
        self.assertIn("وِرَشٌ", " ".join(shop["grammar"]))
        self.assertEqual(shop["example_evidence"][0], "printed_source_example")
        paper = item("entries_bayna_textbook_v4u13_20261212.json", "bayna_textbook_v4u13_040")
        leaf = item("entries_semantic_disambiguation_20261025.json", "semantic_polysemy_20261025_040")
        self.assertEqual(paper["book_reference"]["printed_lesson_page"], 333)
        self.assertEqual(paper["source_provenance"]["printed_cross_reference"], "وَرَقَةٌ")
        self.assertEqual(leaf["book_references"][0]["printed_lesson_page"], 301)
        self.assertIn(unicodedata.normalize("NFC", "كَمْ وَرَقَةً فِي هَذَا الدَّفْتَرِ؟"), leaf["examples_ar"])
        for r in (arrival, shop, paper, leaf):
            self.assertEqual(r["source_provenance"]["printed_page"], 377)
