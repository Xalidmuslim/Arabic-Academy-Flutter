import json
import unicodedata
import unittest
from pathlib import Path


class Print197Test(unittest.TestCase):
    def test_exact_quote_boundaries_and_continuation(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        right = "entries_bayna_print197_right_top_20261215.json"
        left = "entries_bayna_print197_left_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(all(f"assets/data/{f}" in files for f in (right, left)))
        fast, accompany, loud, catch = json.loads((data / right).read_text())["entries"]
        become, strike, pure = json.loads((data / left).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (fast, accompany, loud, catch, become, strike, pure)],
                         list(map(n, ["صَائِمٌ", "صَاحَبَ", "صَاخِبٌ", "صَادَ", "صَارَ", "صَاعِقَةٌ", "صَافٍ"])))
        self.assertEqual(fast["examples_ar"][0], n("لِلصَّائِمِ فَرْحَتَانِ"))
        self.assertEqual(catch["source_provenance"]["example_continuation_print_column"], "left")
        self.assertTrue(catch["examples_ar"][1].endswith(n("وَأَنْتُمْ حُرُمٌ")))
        self.assertEqual(pure["source_provenance"]["confirmed_illustration_antonym"], n("مَشُوبٌ"))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        patient = row("entries_bayna_textbook_v3u08_20261210.json", "bayna_textbook_v3u08_035")
        companion = row("entries_bayna_textbook_v2u09_20261210.json", "bayna_textbook_v2u09_037")
        measure = row("entries.json", "l1u16_003")
        self.assertEqual(patient["source_provenance"]["quran_reference"], "18:69")
        self.assertTrue(companion["examples_ar"][1].endswith(n("إِنَّ اللَّهَ مَعَنَا")))
        self.assertIn(n("لَا عَلَى وَزْنٍ وَاحِدٍ"), measure["grammar"][0])
