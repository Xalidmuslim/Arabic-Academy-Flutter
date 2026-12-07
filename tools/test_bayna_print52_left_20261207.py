"""Source coverage and stable IDs for the left column of printed page 52."""
import json
import re
import unittest
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda text: unicodedata.normalize("NFC", text)
def read(name):
    return json.loads((DATA / name).read_text())["entries"]


class BaynaPrint52LeftTest(unittest.TestCase):
    def test_printed_headwords_examples_and_existing_ids(self):
        rows = read("entries_bayna_print52_20261207.json")
        self.assertEqual(len(rows), 15)
        self.assertEqual([r["arabic"] for r in rows[7:]], list(map(N, [
            "اِغْتَرَبَ", "اِغْتَصَبَ", "اِغْتِنَامٌ", "اِغْتَنَمَ",
            "اِفْتَتَحَ", "اِفْتِخَارٌ", "اِفْتَخَرَ", "اِفْتَدَى",
        ])))
        self.assertEqual(len({r["arabic"] for r in rows}), len(rows))
        old = next(r for r in read("entries_level2_09_10.json") if r["id"] == "l2u10_023")
        alias = next(r for r in read("entries_verbs_home_20261025.json") if r["id"] == "editorial_verbs_home_20261025_005")
        self.assertEqual(old["arabic"], alias["arabic"])
        self.assertEqual(old["meaning_ar"], alias["meaning_ar"])
        self.assertEqual(old["book_reference"]["chapter"], 10)
        self.assertIn(N("اغْتَسَلْتُ قَبْلَ النَّوْمِ."), old["examples_ar"])
        self.assertIn(N("اِغْتَسَلَ الطِّفْلُ بَعْدَ اللَّعِبِ."), alias["examples_ar"])
        self.assertIn(N("﴿وَلَا جُنُبًا إِلَّا عَابِرِي سَبِيلٍ حَتَّى تَغْتَسِلُوا﴾"), old["examples_ar"])
        self.assertIn(N("﴿يَوَدُّ الْمُجْرِمُ لَوْ يَفْتَدِي مِنْ عَذَابِ يَوْمِئِذٍ بِبَنِيهِ﴾"), rows[-1]["examples_ar"])
        for r in rows[7:] + [old, alias]:
            self.assertEqual(r["source_provenance"]["pdf_page"], 56)
            self.assertEqual(r["source_provenance"]["printed_page"], 52)
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
            for s in [r["arabic"], r["meaning_ar"], r["usage_note_ar"], *r["examples_ar"]]:
                self.assertEqual(s, N(s))
                self.assertNotRegex(s, r"[А-Яа-яЁё]")
