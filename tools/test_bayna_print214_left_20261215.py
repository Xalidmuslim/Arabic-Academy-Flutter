import json
import unicodedata
import unittest
from pathlib import Path


class Print214LeftTest(unittest.TestCase):
    def test_scoped_headwords_and_spleen_distinction(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print214_left_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "طُبُولٌ", "طِبِّيٌّ", "طُحَالٌ", "طَحَنَ",
        ])))
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"], n("طَبْلٌ"))
        self.assertIn(n("دَاءٌ"), rows[2]["meaning_ar"])
        organ = stable("entries_editorial_health_anatomy_20261027.json", "editorial_health_anatomy_20261027_050")
        self.assertEqual(organ["source_provenance"]["printed_headword"], n("طِحَالٌ"))
        self.assertIn("medlineplus.gov", " ".join(organ["sources"]))
        self.assertEqual(rows[-1]["examples_ar"][0], n("خُذْ هَذَا الْحَبَّ مِنَ الْقَمْحِ، وَاطْحَنْهُ فِي الْمِطْحَنَةِ."))
        doctor = stable("entries.json", "demo_new0")
        self.assertEqual(doctor["source_provenance"]["printed_headword"], n("طَبِيبٌ"))
