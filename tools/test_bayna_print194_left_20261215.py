import json
import unicodedata
import unittest
from pathlib import Path


class Print194LeftTest(unittest.TestCase):
    def test_derivatives_and_multi_sense_entries(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print194_left_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        inclusion, launch, denounce, hang = json.loads((data / f).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (inclusion, launch, denounce, hang)],
                         list(map(n, ["شُمُولٌ", "شَنَّ", "شَنَّعَ", "شَنَقَ"])))
        self.assertEqual(inclusion["source_provenance"]["cross_reference"], n("شَمِلَ"))
        self.assertEqual(hang["example_evidence"], ["editorial_example_i3rab_reviewed"])

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        sun = row("entries.json", "l1u12_028")
        testify = row("entries.json", "l2u05_019")
        two = row("entries_bayna_textbook_v2u11_20261210.json", "bayna_textbook_v2u11_038")
        self.assertEqual(sun["source_provenance"]["quran_reference"], "14:33")
        self.assertTrue(sun["examples_ar"][1].endswith(n("اللَّيْلَ وَالنَّهَارَ")))
        self.assertEqual(testify["examples_ar"][2], n("عَالِمُ الْغَيْبِ وَالشَّهَادَةِ"))
        self.assertEqual(two["arabic"], n("الشَّهَادَتَانِ"))
        self.assertEqual(two["source_provenance"]["printed_headword"], n("شَهَادَتَانِ"))
        self.assertEqual({x.get("printed_glossary_position") for x in two["book_references"]}, {38, 39})
