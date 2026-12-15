import json
import unicodedata
import unittest
from pathlib import Path


class Print211RightTest(unittest.TestCase):
    def test_scoped_headwords_and_quoted_forms(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print211_right_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "ضَوَى", "ضِيزَى", "ضِيقٌ", "ضُيُوفٌ",
        ])))
        self.assertIn(n("ضَوِيَ"), rows[0]["source_provenance"]["print_form_discrepancy"])
        self.assertEqual(rows[1]["examples_ar"][1], n("تِلْكَ إِذًا قِسْمَةٌ ضِيزَى"))
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], n("ضَاقَ"))
        self.assertEqual(rows[3]["source_provenance"]["cross_reference"], n("ضَيْفٌ"))
        waste = stable("entries_bayna_textbook_v3u11_20261210.json", "bayna_textbook_v3u11_035")
        self.assertIn(n("فَانْتَظِرُوا"), waste["examples_ar"][0])
        self.assertIn(n("فَانْتَظِرِ"), waste["source_provenance"]["hadith_text_discrepancy"])
        for f, ident in [("entries.json", "l1u5_020"),
                          ("entries_daily_society_20261025.json", "editorial_daily_society_20261025_008")]:
            guest = stable(f, ident)
            self.assertEqual(guest["examples_ar"][1], n("هَلْ أَتَاكَ حَدِيثُ ضَيْفِ إِبْرَاهِيمَ الْمُكْرَمِينَ"))
