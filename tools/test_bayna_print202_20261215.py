import json
import unicodedata
import unittest
from pathlib import Path


class Print202Test(unittest.TestCase):
    def test_scoped_examples_homographs_and_stable_links(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        def page(col):
            f = f"entries_bayna_print202_{col}_top_20261215.json"
            self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
            return obj(f)["entries"]
        right, left = page("right"), page("left")
        self.assertEqual([x["arabic"] for x in right], list(map(n, ["صُعُودٌ", "صَعِيدٌ"])))
        self.assertEqual([x["arabic"] for x in left], list(map(n, ["صَفَا", "صَفَحَ"])))
        self.assertEqual(right[0]["source_provenance"]["cross_reference"], n("صَعِدَ"))
        self.assertEqual(right[1]["source_provenance"]["quran_reference"], "4:43; 5:6")
        self.assertEqual(right[1]["examples_ar"][0], n("فَتَيَمَّمُوا صَعِيدًا طَيِّبًا"))
        self.assertEqual(left[-1]["examples_ar"][2], n("فَاعْفُوا وَاصْفَحُوا"))
        self.assertEqual(left[-1]["example_evidence"][2], "printed_quran_excerpt")
        diff = stable("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_036")
        adjective = stable("entries.json", "demo23")
        self.assertEqual(diff["arabic"], n("صَعُبَ"))
        self.assertEqual(adjective["arabic"], n("صَعْبٌ"))
        row = stable("entries.json", "l1u7_013")
        self.assertEqual(row["source_provenance"]["example_continuation_print_column"], "left")
        self.assertTrue(row["examples_ar"][2].endswith(n("كَأَنَّهُمْ بُنْيَانٌ مَرْصُوصٌ")))
        zero = stable("entries.json", "l1u10_006")
        month = stable("entries_bayna_textbook_v1u16_20261209.json", "bayna_textbook_v1u16_027")
        self.assertEqual(zero["arabic"], n("صِفْرٌ"))
        self.assertEqual(month["arabic"], n("صَفَرٌ"))
        self.assertNotIn(n("اخْتَرَعَ الصِّفْرَ"), " ".join(zero["examples_ar"]))
        self.assertIn("https://mathshistory.st-andrews.ac.uk/HistTopics/Zero/", zero["sources"])
