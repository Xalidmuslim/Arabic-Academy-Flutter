import json
import unicodedata
import unittest
from pathlib import Path


class Print199TopTest(unittest.TestCase):
    def test_variant_and_prior_teaching_ids(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print199_right_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        company, distortion = json.loads((data / f).read_text())["entries"]
        self.assertEqual(company["source_provenance"]["cross_reference"], n("صَاحِبٌ"))
        self.assertEqual(distortion["arabic"], n("صَحَّفَ"))

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        journalism = row("entries_level2_09_10.json", "l2u09_017")
        desert = row("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_064")
        health = row("entries.json", "l2u01_002")
        companion = row("entries_bayna_textbook_v3u01_20261210.json", "bayna_textbook_v3u01_019")
        self.assertEqual(journalism["arabic"], n("صَحَافَةٌ"))
        self.assertEqual(journalism["source_provenance"]["printed_headword"], n("صِحَافَةٌ"))
        self.assertIn(n("لَا تَعْنِي قِلَّةُ الْمَاءِ انْعِدَامَ الْحَيَاةِ"), desert["usage_note_ar"])
        self.assertEqual(health["source_provenance"]["cross_reference"], n("صَحَّ"))
        self.assertEqual(companion["source_provenance"]["cross_reference"], n("صَحَابِيٌّ"))
