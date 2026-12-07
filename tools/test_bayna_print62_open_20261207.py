import json
import unicodedata as U
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "assets/data"


def read(f):
    return json.loads((P / f).read_text())["entries"]


class PrintedPage62StartTest(unittest.TestCase):
    def test_scoped_updates(self):
        new = read("entries_bayna_print62_20261207.json")
        self.assertEqual([x["arabic"] for x in new[:2]],
                         [U.normalize("NFC", a) for a in ["اِنْكَبَّ", "اِنْكَفَأَ"]])
        old = [next(x for x in read(f) if x["id"] == id_) for f, id_ in [
            ("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_083"),
            ("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_038"),
            ("entries_practical_textiles_20261025.json", "editorial_textiles_20261025_072"),
        ]]
        for x in new[:2] + old:
            self.assertEqual(x["source_provenance"]["printed_page"], 62)
            self.assertEqual(x["source_provenance"]["pdf_page"], 66)
            self.assertEqual(len(x["examples_ar"]), len(x["example_evidence"]))
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in new[:2] + old],
                         [2, 3, 2, 1, 1])
        self.assertIn("اِنْكَسَرَتِ الْكَأْسُ عِنْدَ سُقُوطِهَا.", old[0]["examples_ar"])
        self.assertIn(U.normalize("NFC", "اِنْكَشَفَتِ الْحَقِيقَةُ بَعْدَ التَّحْقِيقِ."), old[1]["examples_ar"])
        self.assertIn("اِنْكَمَشَ الْقَمِيصُ بَعْدَ الْغَسْلِ.", old[2]["examples_ar"])
