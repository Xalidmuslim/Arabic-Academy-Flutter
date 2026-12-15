import json
import unicodedata
import unittest
from pathlib import Path


class Print206Test(unittest.TestCase):
    def test_links_and_scoped_senses(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        def page(col):
            f = f"entries_bayna_print206_{col}_top_20261215.json"
            self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
            return obj(f)["entries"]
        right, left = page("right"), page("left")
        self.assertEqual([x["arabic"] for x in right], list(map(n, ["صَوْمَعَةٌ", "صَيَادِلَةٌ"])))
        self.assertEqual([x["arabic"] for x in left], list(map(n, ["صَيَّرَ", "الصِّينُ", "صِينِيٌّ"])))
        self.assertEqual(right[0]["examples_ar"][0], n("لَهُدِّمَتْ صَوَامِعُ وَبِيَعٌ وَصَلَوَاتٌ وَمَسَاجِدُ"))
        self.assertEqual(right[0]["example_evidence"][0], "printed_quran_excerpt")
        self.assertEqual(right[1]["source_provenance"]["cross_reference"], n("صَيْدَلِيٌّ"))
        pharmacist = stable("entries.json", "l1u8_005")
        pharmacy = stable("entries.json", "l1u8_006")
        self.assertIn(n("صَيْدَلَانِيٌّ"), pharmacist["source_provenance"]["printed_variant_headwords"])
        self.assertEqual(pharmacy["source_provenance"]["definition_continuation_print_column"], "left")
        wool = stable("entries_practical_textiles_20261025.json", "editorial_textiles_20261025_002")
        self.assertEqual(wool["source_provenance"]["quran_reference"], "16:80")
        self.assertTrue(wool["examples_ar"][1].endswith(n("إِلَى حِينٍ")))
        summer = stable("entries.json", "l1u10_008")
        self.assertEqual(summer["examples_ar"][0], n("إِيلَافِهِمْ رِحْلَةَ الشِّتَاءِ وَالصَّيْفِ"))
        self.assertIn("https://data.un.org/legacy/en/iso/cn.html", left[1]["sources"])
