import json
from pathlib import Path
import unittest
import unicodedata

BASE = Path(__file__).resolve().parents[1] / "assets/data"


class Print51Opening(unittest.TestCase):
    def test_source_pages_and_retained_verb(self):
        f = "assets/data/entries_bayna_print51_20261207.json"
        self.assertIn(f, json.loads((BASE / "corpus_manifest.json").read_text())["files"])
        rows = json.loads((BASE / Path(f).name).read_text())["entries"]
        self.assertGreaterEqual(len(rows), 3)
        self.assertTrue(all(x["source_provenance"]["pdf_page"] == 55 for x in rows))
        self.assertTrue(all(x["source_provenance"]["printed_page"] == 51 for x in rows))
        self.assertTrue(all(e == "editorial_example_i3rab_reviewed" for e in rows[1]["example_evidence"]))
        legacy = json.loads((BASE / "entries_verbs_social_20261025.json").read_text())["entries"]
        verb = next(x for x in legacy if x["id"] == "editorial_verbs_social_20261025_038")
        self.assertEqual(verb["source_provenance"]["printed_page"], 51)
        self.assertIn(unicodedata.normalize("NFC", "صِحَّةِ ابْنِهِ"), verb["examples_ar"][-1])
