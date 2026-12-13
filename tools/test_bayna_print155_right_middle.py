import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
FILE="entries_bayna_print155_right_middle_20261213.json"
def n(s):
    return normalize("NFC",s)

class BaynaPrint155RightMiddleTest(unittest.TestCase):
    def test_fail_and_sink_are_distinct_on_unchanged_id(self):
        e=next(x for x in json.loads((ROOT/"entries.json").read_text())["entries"] if x["id"]=="l2u05_031")
        self.assertIn("غَاصَ",e["additional_meanings_ar"][0])
        self.assertEqual(e["source_provenance"]["pdf_page"],159)
        self.assertIn("نَجَحَ",e["antonyms"][0])
        self.assertIn("طَفَا",e["antonyms"][1])

    def test_stability_and_wrist_preserve_printed_details(self):
        rows=json.loads((ROOT/FILE).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows],["رَسَخَ","رُسْغٌ"])
        self.assertEqual(rows[0]["examples_ar"][1],n("وَالرَّاسِخُونَ فِي الْعِلْمِ يَقُولُونَ آمَنَّا بِهِ"))
        self.assertEqual(rows[1]["source_provenance"]["printed_plurals"],["أَرْسُغٌ","أَرْسَاغٌ"])
        self.assertNotIn("الرِّسَاغُ",rows[1]["synonyms"])
