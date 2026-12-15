import json
import unicodedata
import unittest
from pathlib import Path


class Print212RightTest(unittest.TestCase):
    def test_scoped_headwords_and_quote_boundaries(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print212_right_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, ["طَأْطَأَ", "طَائِعٌ"])))
        self.assertEqual(rows[1]["examples_ar"][1], n("ائْتِيَا طَوْعًا أَوْ كَرْهًا قَالَتَا أَتَيْنَا طَائِعِينَ"))
        bird = stable("entries_level3_09_10.json", "l3u10_007")
        self.assertTrue(bird["examples_ar"][1].endswith(n("مَا فَرَّطْنَا فِي الْكِتَابِ مِنْ شَيْءٍ")))
        self.assertEqual(bird["example_evidence"][1:3], ["printed_quran_excerpt", "printed_quran_full_verse"])
        group = stable("entries_bayna_textbook_v4u05_20261211.json", "bayna_textbook_v4u05_029")
        self.assertEqual(group["examples_ar"][0], n("وَإِنْ طَائِفَتَانِ مِنَ الْمُؤْمِنِينَ اقْتَتَلُوا فَأَصْلِحُوا بَيْنَهُمَا"))
        for f, ident in [("entries.json", "l1u6_006"), ("entries_nouns_transport_20261025.json", "ind_noun_transport_20261026_098")]:
            self.assertEqual(stable(f, ident)["source_provenance"]["printed_page"], 212)
