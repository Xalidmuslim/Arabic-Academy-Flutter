import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: U.normalize("NFC", s)


class PrintedPage64OpeningTest(unittest.TestCase):
    def test_three_printed_headings_preserve_weather_card(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        name = "entries_bayna_print64_20261212.json"
        self.assertIn("assets/data/" + name, manifest["files"])
        a, b = json.loads((D / name).read_text())["entries"]
        c = next(e for e in json.loads((D / "entries.json").read_text())["entries"] if e["id"] == "l1u10_013")
        self.assertEqual([x["arabic"] for x in (a, b, c)], ["الْبَارِئُ", "الْبَارِحَةُ", "بَارِدٌ"])
        for x, h, count in zip((a, b, c), ("بَارِئ", "بَارِحَة", "بَارِد"), (1, 1, 2)):
            p = x["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_headword"]), (64, 68, N(h)))
            self.assertEqual(x["example_evidence"].count("printed_source_example"), count)
            self.assertEqual(len(x["examples_ar"]), len(x["example_evidence"]))
        self.assertEqual(c["book_references"][0]["printed_lesson_page"], 268)
        self.assertEqual(a["antonyms"], [])
        self.assertEqual(a["examples_ar"], [N("هُوَ اللَّهُ الْخَالِقُ الْبَارِئُ الْمُصَوِّرُ.")])
        self.assertIn(N("الصَّوْمُ فِي الشِّتَاءِ الْغَنِيمَةُ الْبَارِدَةُ."), c["examples_ar"])
