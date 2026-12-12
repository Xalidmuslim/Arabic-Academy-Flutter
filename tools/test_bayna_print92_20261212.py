from tools.test_bayna_print88_20261212 import get,N
import json
from pathlib import Path
import unittest

class Printed92Test(unittest.TestCase):
    def test_right_opening_counts_three_headwords_and_preserves_the_verse(self):
        f = "entries_bayna_print92_20261212.json"
        birth, forget, compete = [get(f, f"bayna_print92_20261212_{i:03d}") for i in [1,2,3]]
        for r in [birth, forget, compete]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (92, 96))
        self.assertIn(N("لِاسْتِمْرَارِ حَيَاةِ الْإِنْسَانِ"), birth["examples_ar"][0])
        self.assertIn(N("لَمْ يَنْسَ الْمَوْضُوعَ"), forget["examples_ar"][0])
        self.assertEqual(compete["source_provenance"]["quran_reference"], "83:26")
        self.assertEqual(compete["examples_ar"][1], N("وَفِي ذَلِكَ فَلْيَتَنَافَسِ الْمُتَنَافِسُونَ"))
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])
