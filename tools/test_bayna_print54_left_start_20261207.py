"""Check cross-references and the exact printed boundaries of Qur'anic examples."""
import json
import unicodedata
import unittest
from pathlib import Path
N = lambda s: unicodedata.normalize("NFC", s)


class LeftStart54Test(unittest.TestCase):
    def test_reviewed_heads_no_misattribution(self):
        f = Path(__file__).resolve().parents[1] / "assets/data/entries_bayna_print54_20261207.json"
        rows = json.loads(f.read_text())["entries"][8:15]
        self.assertEqual([e["arabic"] for e in rows], list(map(N, ["اِقْشَعَرَّ","اِكْتِئَابٌ","اِكْتَأَبَ","اِكْتَرَثَ","اِكْتَرَى","اِكْتِسَابٌ","اِكْتَسَبَ"])))
        for i, e in enumerate(rows, 9):
            self.assertEqual(e["id"], f"bayna_print54_20261207_{i:03}")
            self.assertEqual(e["source_provenance"]["printed_page"],54)
            self.assertEqual(e["source_provenance"]["pdf_page"],58)
            self.assertEqual(len(e["example_evidence"]),len(e["examples_ar"]))
        self.assertEqual(rows[0]["examples_ar"][1],N("﴿تَقْشَعِرُّ مِنْهُ جُلُودُ الَّذِينَ يَخْشَوْنَ رَبَّهُمْ﴾"))
        self.assertEqual(rows[1]["source_provenance"]["cross_reference"],"اكْتَأَبَ")
        self.assertEqual(rows[5]["source_provenance"]["cross_reference"],"اكْتَسَبَ")
        self.assertEqual(rows[5]["example_evidence"],["editorial_example_i3rab_reviewed"] * 2)
        self.assertIn("خِبْرَةٍ", rows[5]["examples_ar"][1])
        self.assertEqual(rows[-1]["examples_ar"][-1],"﴿لَهَا مَا كَسَبَتْ وَعَلَيْهَا مَا اكْتَسَبَتْ﴾")
