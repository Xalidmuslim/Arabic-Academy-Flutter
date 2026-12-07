import json
import unicodedata
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "assets/data"


def read(f):
    return json.loads((P / f).read_text())["entries"]


class Page60CompletionTest(unittest.TestCase):
    def test_printed_heads_examples_and_old_ids(self):
        new = read("entries_bayna_print60_20261207.json")
        self.assertEqual(len(new), 11)
        entries = new[-5:] + [
            next(x for x in read(f) if x["id"] == id_)
            for f, id_ in [
                ("entries.json", "l2u03_027"),
                ("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_095"),
            ]
        ]
        expected = ["اِنْفِجَارٌ", "اِنْفِجَارِيٌّ", "اِنْفَرَجَ", "اِنْفَرَدَ", "اِنْفِصَامٌ", "انْفِصَالٌ", "اِنْفَصَلَ"]
        self.assertEqual([x["arabic"] for x in entries], list(map(lambda x: unicodedata.normalize("NFC", x), expected)))
        for x in entries:
            self.assertEqual(x["source_provenance"]["printed_page"], 60)
            self.assertEqual(x["source_provenance"]["pdf_page"], 64)
            self.assertTrue(len(x["examples_ar"]) == len(x["example_evidence"]))
        self.assertEqual(entries[0]["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(entries[1]["example_evidence"], ["editorial_example_i3rab_reviewed"] * 2)
        self.assertIn("الْبَاءُ", entries[1]["examples_ar"][1])
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in entries], [0, 0, 2, 2, 0, 0, 3])
        self.assertIn(unicodedata.normalize("NFC", "تَحَدَّثَا عَنِ الِانْفِصَالِ."), entries[-2]["examples_ar"])
        self.assertIn("اِنْفَصَلَ الْعُضْوُ عَنِ الْمَجْمُوعَةِ.", entries[-1]["examples_ar"])
