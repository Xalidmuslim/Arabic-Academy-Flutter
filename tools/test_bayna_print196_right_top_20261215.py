import json
import unicodedata
import unittest
from pathlib import Path


class Print196RightTopTest(unittest.TestCase):
    def test_existing_age_entry_and_quotation_boundaries(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print196_right_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        devils, gray, elder = json.loads((data / f).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (devils, gray, elder)],
                         list(map(n, ["شَيَاطِينُ", "شَيْبٌ", "شَيْخٌ"])))
        self.assertEqual(devils["source_provenance"]["cross_reference"], n("شَيْطَانٌ"))
        self.assertTrue(gray["examples_ar"][0].endswith(n("وَاشْتَعَلَ الرَّأْسُ شَيْبًا")))
        self.assertEqual(elder["examples_ar"][1], n("وَأَبُونَا شَيْخٌ كَبِيرٌ"))
        self.assertIn("١٤٢٠", elder["usage_note_ar"])
        aging = next(x for x in json.loads(
            (data / "entries_nouns_community_20261025.json").read_text()
        )["entries"] if x["id"] == "ind_noun_community_20261026_197")
        self.assertEqual(aging["source_provenance"]["cross_reference"], n("شَاخَ"))
        self.assertTrue(any(x.get("printed_glossary_position") == 41 for x in aging["book_references"]))
