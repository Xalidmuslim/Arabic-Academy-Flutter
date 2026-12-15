import json
import unicodedata
import unittest
from pathlib import Path


class Print196FinishTest(unittest.TestCase):
    def test_running_header_and_quran_excerpt_status(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print196_right_bottom_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        build, devil, groups, group, engaging = json.loads((data / f).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (build, devil, groups, group, engaging)],
                         list(map(n, ["شَيَّدَ", "شَيْطَانٌ", "شِيَعٌ", "شِيعَةٌ", "شَيِّقٌ"])))
        self.assertTrue(devil["examples_ar"][0].endswith(n("مِنْهُ وَفَضْلًا")))
        self.assertEqual(groups["source_provenance"]["cross_reference"], n("شِيعَةٌ"))
        self.assertTrue(group["examples_ar"][1].endswith(n("لَسْتَ مِنْهُمْ فِي شَيْءٍ")))
        self.assertEqual(engaging["source_provenance"]["example_continuation_print_column"], "left")
        elders = next(x for x in json.loads(
            (data / "entries_bayna_textbook_v2u12_20261210.json").read_text()
        )["entries"] if x["id"] == "bayna_textbook_v2u12_032")
        self.assertEqual(elders["source_provenance"]["print_column"], "left")
        self.assertEqual(elders["source_provenance"]["evidence_scope"], "running_header_and_unlabelled_cross_reference")
        self.assertEqual(elders["source_provenance"]["cross_reference"], n("شَيْخٌ"))
