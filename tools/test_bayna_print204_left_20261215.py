import json
import unicodedata
import unittest
from pathlib import Path


class Print204LeftTest(unittest.TestCase):
    def test_examples_boundaries_and_stable_links(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print204_left_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, ["صَنَادِيقُ", "صَنْعَةٌ", "صِنْفٌ"])))
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"], n("صُنْدُوقٌ"))
        self.assertEqual(rows[1]["source_provenance"]["quran_reference"], "21:80")
        self.assertIn(n("لِتُحْصِنَكُمْ"), rows[1]["examples_ar"][1])
        self.assertEqual(rows[1]["example_evidence"][1], "printed_quran_full_verse")
        made = stable("entries.json", "l2u06_027")
        self.assertTrue(made["examples_ar"][1].endswith(n("سَخِرُوا مِنْهُ")))
        self.assertEqual(made["example_evidence"][1], "printed_quran_excerpt")
        box = stable("entries_bayna_textbook_v3u03_20261210.json", "bayna_textbook_v3u03_026")
        self.assertTrue(any("print_textbook_index_position" == x.get("source_type") for x in box["book_references"]))
