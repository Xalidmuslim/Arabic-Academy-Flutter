import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage74Test(unittest.TestCase):
    def test_opening_keeps_distinct_use_cases_and_the_cross_reference(self):
        def read(f,i):
            return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)
        b = read("entries_bayna_textbook_v2u05_20261210.json", "bayna_textbook_v2u05_015")
        e = read("entries_bayna_textbook_v2u12_20261210.json", "bayna_textbook_v2u12_015")
        d = read("entries_nouns_time_planning_20261026.json", "editorial_time_20261026_042")
        self.assertEqual(b["source_provenance"]["printed_page"],74)
        self.assertEqual(b["example_evidence"][:3],["printed_source_example"]*3)
        self.assertEqual(e["example_evidence"][:2],["printed_source_example"]*2)
        self.assertEqual(d["source_provenance"]["cross_reference"],N("أَجَّلَ"))
        self.assertEqual(d["example_evidence"],["editorial_example_i3rab_reviewed"])
