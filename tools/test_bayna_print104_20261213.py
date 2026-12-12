import json
from pathlib import Path
import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed104Test(unittest.TestCase):
    def test_right_keeps_newspaper_and_palm_senses_and_printed_quotations(self):
        f = "entries_bayna_print104_20261213.json"
        paper = get(f, "bayna_print104_20261213_002")
        self.assertEqual(paper["source_provenance"]["printed_sense_number_forms"], [N("جَرَائِدُ"), N("جَرِيدٌ")])
        self.assertEqual(get(f,"bayna_print104_20261213_008")["source_provenance"]["quran_reference"],"14:21")
        reward = get("entries.json","l1u6_014")
        part = get("entries_bayna_textbook_v2u07_20261210.json","bayna_textbook_v2u07_024")
        self.assertEqual(reward["source_provenance"]["quran_reference"],"76:12")
        self.assertIn(N("جَزَاهُ جَزَاءَ سِنِمَّارٍ."),reward["examples_ar"])
        self.assertEqual(part["source_provenance"]["quran_reference"],"15:44")
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_left_retains_existing_ids_and_literal_and_figurative_senses(self):
        island = get("entries_level2_13_14.json","l2u13_007")
        body = get("entries_bayna_textbook_v2u10_20261210.json","bayna_textbook_v2u10_017")
        physical = get("entries_bayna_textbook_v3u14_20261207.json","bayna_textbook_v3u14_029")
        make = get("entries_bayna_textbook_v2u09_20261210.json","bayna_textbook_v2u09_019")
        bag = get("entries_bayna_print104_20261213.json","bayna_print104_20261213_015")
        for r in (island,body,physical,make,bag):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (104,108))
            self.assertEqual(len(r["examples_ar"]),len(r["example_evidence"]))
        self.assertEqual(island["source_provenance"]["printed_plurals"], [N("جَزَائِرُ"),N("جُزُرٌ")])
        self.assertEqual(body["source_provenance"]["quran_reference"], "20:88")
        self.assertIn(N("جَعَلَ الطِّفْلُ يَضْحَكُ."), make["examples_ar"])
        self.assertIn(N("هَذَا كُلُّ مَا فِي جَعْبَتِي."),bag["examples_ar"][0])
