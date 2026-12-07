import json
from pathlib import Path
import unittest

BASE = Path(__file__).resolve().parents[1] / "assets/data"


class Print50Opening(unittest.TestCase):
    def test_existing_provenance_and_quote_boundaries(self):
        entries = {}
        for f in ("entries.json", "entries_verbs_nature_20261025.json", "entries_verbs_social_20261025.json"):
            entries.update({x["id"]: x for x in json.loads((BASE / f).read_text())["entries"]})
        for key in ("l2u02_034", "l1u3_037", "editorial_verbs_nature_20261025_052", "editorial_verbs_social_20261025_069"):
            self.assertEqual(entries[key]["source_provenance"]["printed_page"], 50)
            self.assertEqual(entries[key]["source_provenance"]["pdf_page"], 54)
        self.assertEqual(entries["l2u02_034"]["book_reference"]["index"], 34)
        self.assertTrue(entries["l1u3_037"]["examples_ar"][1].endswith("أَنْفُسَهُمْ."))
