import json
from pathlib import Path
import unittest


class Print48(unittest.TestCase):
    p = Path("assets/data")
    name = "entries_bayna_print48_20261207.json"

    def rows(self, name):
        return json.loads((self.p / name).read_text())["entries"]

    def test_opening_preserves_school_and_existing_id(self):
        self.assertIn(str(self.p / self.name), json.loads((self.p / "corpus_manifest.json").read_text())["files"])
        self.assertEqual([e["arabic"] for e in self.rows(self.name)[:3]], ["اِسْتَمَالَ", "اِسْتِمْتَاعٌ", "اِسْتَمَدَّ"])
        e = next(e for e in self.rows("entries_nouns_community_20261025.json") if e["id"] == "ind_noun_community_20261026_062")
        self.assertIn("اسْتِئْمَارَة", " ".join(e["grammar"]))
        self.assertIn("اسْتِمَارَاتٌ", " ".join(e["grammar"]))
        self.assertEqual((e["source_provenance"]["printed_page"], e["source_provenance"]["pdf_page"]), (48,52))
        self.assertEqual(e["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        e = next(e for e in self.rows("entries.json") if e["id"] == "l2u02_033")
        self.assertEqual(e["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertIn("إِلَى مَكَّةَ", e["examples_ar"][0])
