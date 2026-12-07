import json
import unittest
from pathlib import Path
import unicodedata as U

P = Path(__file__).resolve().parents[1] / "assets/data"


def read(f):
    return json.loads((P / f).read_text())["entries"]


class PrintedPage63OpeningTest(unittest.TestCase):
    def test_scoped_updates(self):
        new = read("entries_bayna_print63_20261207.json")
        self.assertEqual([x["arabic"] for x in new[:4]], ["بِ", "بُؤْسٌ", "بِئْسَ", "بَاءَ"])
        old = [next(x for x in read(f) if x["id"] == id_) for f, id_ in [
            ("entries_level3_13_14.json", "l3u14_005"),
            ("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_157"),
        ]]
        for x in new[:4] + old:
            self.assertEqual(x["source_provenance"]["printed_page"], 63)
            self.assertEqual(x["source_provenance"]["pdf_page"], 67)
            self.assertEqual(len(x["examples_ar"]), len(x["example_evidence"]))
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in new[:4] + old],
                         [1, 1, 1, 2, 1, 1])
        self.assertIn(U.normalize("NFC", "يَسْتَخْرِجُ الْفَلَّاحُ الْمَاءَ مِنَ الْبِئْرِ."), old[0]["examples_ar"])
        self.assertIn(U.normalize("NFC", "سَحَبَ الْعَامِلُ الْمَاءَ مِنَ الْبِئْرِ."), old[1]["examples_ar"])
