import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: U.normalize("NFC", s)


class PrintedPage65OpeningTest(unittest.TestCase):
    def test_opening_uses_existing_verb_and_separates_book_examples(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        name = "entries_bayna_print65_20261212.json"
        self.assertIn("assets/data/" + name, manifest["files"])
        plant = json.loads((D / name).read_text())["entries"][0]
        v = next(e for e in json.loads((D / "entries_bayna_textbook_v4u12_20261212.json").read_text())["entries"]
                 if e["id"] == "bayna_textbook_v4u12_012")
        for e, h, count in ((v, "بَالَى", 2), (plant, "بَامِيَة", 0)):
            p = e["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_headword"]), (65, 69, N(h)))
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
            self.assertEqual(len(e["example_evidence"]), len(e["examples_ar"]))
        self.assertEqual(v["book_references"][0]["printed_lesson_page"], 301)
        self.assertIn(N("لَا يُشْتَرَطُ النَّفْيُ"), v["usage_note_ar"])

    def test_p65_two_ban_positions_and_explicit_examples(self):
        new = json.loads((D / "entries_bayna_print65_20261212.json").read_text())["entries"]
        ban, price, oath = new[1:]
        self.assertEqual([x["arabic"] for x in (ban, price, oath)], [N(w) for w in ("بَانَ", "بَاهِظٌ", "بَايَعَ")])
        self.assertEqual(ban["source_provenance"]["distinct_printed_glosses"],
                         [N("يَبِينُ بَيَانًا: ظَهَرَ وَوَضَحَ"), N("يَبِينُ بَوْنًا: بَعُدَ وَنَأَى")])
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in (ban, price, oath)], [2, 1, 2])
        self.assertEqual(oath["examples_ar"][-1], N("إِنَّ الَّذِينَ يُبَايِعُونَكَ إِنَّمَا يُبَايِعُونَ اللَّهَ."))
