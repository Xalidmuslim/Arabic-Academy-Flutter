import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage73Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_contexts_and_new_headwords(self):
        def read(f,i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        a = json.loads((D / "entries_bayna_print73_20261212.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in a[:3]], [N(x) for x in ("بُنْدُقِيَّةٌ","بَنْكٌ","بُنُودٌ")])
        self.assertEqual(a[2]["source_provenance"]["cross_reference"], N("بَنْد"))
        self.assertTrue(all(x["source_provenance"]["pdf_page"] == 77 for x in a[:3]))
        b = read("entries.json","l2u04_046")
        self.assertEqual(b["source_provenance"]["printed_inflection"], N("يَبْنِي بِنَاءً"))
        self.assertEqual(b["example_evidence"][:2],["printed_source_example"]*2)
        self.assertTrue(b["examples_ar"][1].endswith(N("مَسْجِدَ قُبَاءَ.")))
        p = read("entries_bayna_textbook_v3u13_20261210.json","bayna_textbook_v3u13_014")
        self.assertEqual(p["source_provenance"]["printed_page"],73)
        self.assertEqual(p["example_evidence"][0],"printed_source_example")
