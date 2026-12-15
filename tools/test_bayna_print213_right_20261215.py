import json
import unicodedata
import unittest
from pathlib import Path


class Print213RightTest(unittest.TestCase):
    def test_scoped_headwords_derivatives_and_continuation(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print213_right_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "طَاعُونٌ", "طَاغُوتٌ", "طَاغِيَةٌ", "طَاقَ", "طَالَ",
        ])))
        self.assertEqual(rows[3]["example_evidence"][:2],
                         ["printed_quran_excerpt_related_verb", "printed_quran_excerpt_related_noun"])
        self.assertIn(n("يَطُوقُ"), rows[3]["source_provenance"]["print_form_discrepancy"])
        self.assertEqual(rows[-1]["source_provenance"]["example_continuation_column"], "left")
        self.assertTrue(rows[-1]["examples_ar"][2].endswith(n("وَكَثِيرٌ مِنْهُمْ فَاسِقُونَ")))
        for f, ident in [("entries_level2_11_12.json", "l2u12_017"),
                          ("entries_level2_15_16.json", "l2u16_001"),
                          ("entries_advanced_astronomy_20261025.json", "editorial_astronomy_20261025_042")]:
            e = stable(f, ident)
            self.assertIn("openstax.org", " ".join(e["sources"]))
            self.assertTrue(e["examples_ar"][2].endswith(n("وَارْحَمْنَا")))
