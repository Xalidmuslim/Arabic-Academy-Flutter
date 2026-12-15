import json
import unicodedata
import unittest
from pathlib import Path


class Print201LeftTest(unittest.TestCase):
    def test_cross_refs_and_homographs_remain_separate(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print201_left_top_20261215.json"
        def obj(file):
            return json.loads((d / file).read_text())
        def stable(file, ident):
            return next(e for e in obj(file)["entries"] if e["id"] == ident)
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "صُرَرٌ", "صُرْصُورٌ", "صَرَعَ", "صَرْعَى", "صُرُوحٌ", "صَرِيخٌ", "صَرِيعٌ",
        ])))
        for i, target in [(0, "صُرَّةٌ"), (3, "صَرِيعٌ"), (4, "صَرْحٌ"), (5, "صَرَخَ")]:
            self.assertEqual(rows[i]["source_provenance"]["cross_reference"], n(target))
        self.assertEqual(rows[-1]["source_provenance"]["quran_reference"], "69:7")
        self.assertEqual(rows[-1]["example_evidence"][1], "printed_quran_excerpt")
        self.assertIn(n("نَخْلٍ خَاوِيَةٍ"), rows[-1]["examples_ar"][1])
        verb = stable("entries_verbs_social_20261025.json", "editorial_verbs_social_20261025_080")
        noun = stable("entries_level2_07_08.json", "l2u07_008")
        self.assertEqual(verb["arabic"], n("صَرَفَ"))
        self.assertEqual(noun["arabic"], n("صَرْفٌ"))
        self.assertEqual(verb["source_provenance"]["quran_reference"], "7:146")
        self.assertEqual(noun["source_provenance"]["cross_reference"], n("صَرَفَ"))
        self.assertIn(n("سِعْرِ صَرْفِ الْعُمْلَةِ"), " ".join(noun["examples_ar"]))
        self.assertEqual(noun["book_references"][-1]["printed_glossary_position"], 34)
