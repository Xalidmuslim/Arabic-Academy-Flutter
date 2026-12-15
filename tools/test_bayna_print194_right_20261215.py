import json
import unicodedata
import unittest
from pathlib import Path


class Print194RightTest(unittest.TestCase):
    def test_compass_discrepancy_and_cross_column_example(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print194_right_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        falls, strip, paralysis, north, gloat, bless = json.loads((data / f).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (falls, strip, paralysis, north, gloat, bless)],
                         list(map(n, ["شَلَّالَاتٌ", "شَلَحَ", "شَلَلٌ", "شَمَالٌ", "شَمِتَ", "شَمَّتَ"])))
        self.assertEqual(falls["source_provenance"]["cross_reference"], n("شَلَّالٌ"))
        self.assertEqual(paralysis["source_provenance"]["cross_reference"], n("شَلَّ"))
        self.assertEqual(north["source_provenance"]["print_illustration_note"],
                         "duplicate_east_label_on_north_arrow_not_imported")
        self.assertEqual(gloat["example_evidence"][0], "printed_quran_excerpt_related_causative")
        self.assertEqual(bless["source_provenance"]["example_continuation_print_column"], "left")
        self.assertTrue(bless["examples_ar"][0].endswith(n("يَرْحَمُكَ اللَّهُ.")))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        left = row("entries_bayna_textbook_v1u10_20261209.json", "bayna_textbook_v1u10_026")
        self.assertEqual(left["arabic"], n("شِمَالٌ"))
        self.assertEqual(left["example_evidence"][1:3],
                         ["printed_quran_full_verse_69_25", "printed_quran_excerpt_18_18"])
        self.assertTrue(any(x.get("chapter") == 13 for x in left["book_references"]))
        smell = row("entries_bayna_textbook_v3u14_20261207.json", "bayna_textbook_v3u14_049")
        self.assertTrue(smell["examples_ar"][0].startswith(n("شَمَمْتُ")))
        self.assertIn(n("شَمِمْتُ"), smell["grammar"][0])
