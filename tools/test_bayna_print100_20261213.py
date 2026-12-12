import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed100Test(unittest.TestCase):
    def test_right_keeps_old_ids_and_distinguishes_the_two_jan_headwords(self):
        f = "entries_bayna_print100_20261213.json"
        jaaf = get("entries_adjectives_material_20261025.json", "ind_adjective_material_20261025_087")
        self.assertEqual(jaaf["source_provenance"]["printed_page"], 100)
        self.assertIn(N("مُجَفَّفٌ"), jaaf["usage_note_ar"])
        self.assertEqual(jaaf["source_provenance"]["paraphrase_reference"], "Muslim 102")
        a, b = [get(f, f"bayna_print100_20261213_{i:03d}") for i in (7, 8)]
        self.assertEqual((a["arabic"], b["arabic"]), (N("جَانٍ"), N("جَانٌّ")))
        self.assertEqual(a["source_provenance"]["printed_plural"], N("جُنَاةٌ"))
        self.assertEqual(b["source_provenance"]["cross_reference"], N("جِنٌّ"))
        mosque = get("entries.json", "l1u2_032")
        self.assertEqual(mosque["source_provenance"]["quran_reference"], "24:62")
        self.assertIn(N("هَذَا كِتَابٌ جَامِعٌ لِقَوَاعِدِ النَّحْوِ."), mosque["examples_ar"])
        side = get("entries.json", "l1u6_002")
        self.assertTrue(side["source_provenance"]["printed_example_crosses_column"])
        self.assertEqual(side["source_provenance"]["quran_reference"], "37:8")
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_left_keeps_citations_and_existing_neighbor_verb(self):
        f = "entries_bayna_print100_20261213.json"
        side, strive, disclose, ignorant, cross = [get(f, f"bayna_print100_20261213_{i:03d}") for i in (10, 11, 12, 13, 15)]
        neighbor = get("entries_bayna_textbook_v3u09_20261210.json", "bayna_textbook_v3u09_021")
        for r in (side, strive, disclose, ignorant, cross, neighbor):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (100,104))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertIn(N("مُجَاهَرَةٌ وَجِهَارٌ"), disclose["grammar"][0])
        self.assertEqual(strive["source_provenance"]["quran_references"], ["29:6", "25:52"])
        self.assertEqual(ignorant["source_provenance"]["quran_reference"], "2:273")
        self.assertEqual(cross["source_provenance"]["quran_references"], ["7:138", "10:90"])
        self.assertIn(N("وَجَاوَزْنَا بِبَنِي إِسْرَائِيلَ الْبَحْرَ"), cross["examples_ar"])
        self.assertEqual(neighbor["book_references"][0]["printed_glossary_position"], 21)
