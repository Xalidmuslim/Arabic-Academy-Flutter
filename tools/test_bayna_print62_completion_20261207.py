import json
import unittest
from pathlib import Path
import unicodedata as U

P = Path(__file__).resolve().parents[1] / "assets/data"


def read(f):
    return json.loads((P / f).read_text())["entries"]


class PrintedPage62CompletionTest(unittest.TestCase):
    def test_scoped_updates(self):
        new = read("entries_bayna_print62_20261207.json")
        self.assertEqual(len(new), 7)
        self.assertEqual([x["arabic"] for x in new[-5:]],
                         [U.normalize("NFC", a) for a in ["اِنْهَمَرَ", "اِنْهَمَكَ", "اِنْهِيَارٌ", "اِهْتَدَى", "اِهْتِمَامٌ"]])
        old = [next(x for x in read(f) if x["id"] == id_) for f, id_ in [
            ("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_079"),
            ("entries.json", "l2u01_040"),
        ]]
        for x in new[-5:] + old:
            self.assertEqual(x["source_provenance"]["printed_page"], 62)
            self.assertEqual(x["source_provenance"]["pdf_page"], 66)
            self.assertEqual(len(x["examples_ar"]), len(x["example_evidence"]))
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in new[-5:] + old],
                         [1, 1, 0, 2, 0, 3, 4])
        self.assertIn("اِنْهَارَ جُزْءٌ مِنَ الْجَبَلِ بَعْدَ الْمَطَرِ.", old[0]["examples_ar"])
        self.assertIn(U.normalize("NFC", "يَهْتَمُّ الطَّبِيبُ بِصِحَّةِ الْمَرِيضِ."), old[1]["examples_ar"])
        self.assertIn("sura9-aya109", " ".join(old[0]["sources"]))
        self.assertIn("sura10-aya108", " ".join(new[-2]["sources"]))
