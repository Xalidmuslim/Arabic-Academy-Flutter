import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path("assets/data")
FILE="entries_bayna_print154_left_top_20261213.json"
def n(s):
    return normalize("NFC", s)

class BaynaPrint154LeftTopTest(unittest.TestCase):
    def setUp(self):
        manifest=json.loads((ROOT / "corpus_manifest.json").read_text())
        self.assertIn("assets/data/"+FILE, next(v for v in manifest.values() if isinstance(v,list)))
        self.r={ e["arabic"]:e for e in json.loads((ROOT/FILE).read_text())["entries"] }

    def test_vocalized_noun_and_deterrence(self):
        self.assertEqual(list(self.r),[n(x) for x in ["رِدَّةٌ","رَدَعَ","رَدَفَ","رَدَمَ"]])
        self.assertIn(n("يَرْدَعُ"),self.r[n("رَدَعَ")]["grammar"][0])
        self.assertTrue(all(x["source_provenance"]["printed_page"]==154 for x in self.r.values()))

    def test_riding_behind_not_causative(self):
        e=self.r[n("رَدَفَ")]
        self.assertEqual(e["source_provenance"]["printed_present"],"يَرْدِفُ")
        self.assertEqual(e["source_provenance"]["editorial_present"],"يَرْدُفُ")
        self.assertIn(n("رَكِبَ خَلْفَ"),e["meaning_ar"])
        self.assertTrue(all("printed" not in v for v in e["example_evidence"]))

    def test_fill_a_hole_and_quran_excerpt_not_confounded(self):
        e=self.r[n("رَدَمَ")]
        self.assertEqual(e["source_provenance"]["printed_present"],"يَرْدُمُ")
        self.assertEqual(e["source_provenance"]["editorial_present"],"يَرْدِمُ")
        self.assertEqual(e["examples_ar"][1],n("فَأَعِينُونِي بِقُوَّةٍ أَجْعَلْ بَيْنَكُمْ وَبَيْنَهُمْ رَدْمًا"))
