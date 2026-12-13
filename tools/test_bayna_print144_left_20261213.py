import unittest
from test_bayna_print125_20261213 import all_rows, n


class Print144LeftAudit(unittest.TestCase):
    def test_exact_printed_left_and_record_count(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 144
                and e["source_provenance"].get("print_column") == "left"]
        heads = "دَوَاةٌ دَوَّارٌ دَوَافِعُ دَوَالَيْكَ دَوَامٌ دَوْحَةٌ دُودٌ دَوْرٌ"
        self.assertEqual(len(rows), 10)
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual(e["source_provenance"]["pdf_page"], 148)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_unmerged_distinctions_and_page_continuation(self):
        ids = {e["id"]: e for e in all_rows()}
        ink = ids["bayna_print144_20261213_012"]
        self.assertNotEqual(ink["arabic"], ids["l1u15_008"]["arabic"])
        self.assertIn(n("مِحْبَرَةٌ"), ink["meaning_ar"])
        wheel = ids["ind_noun_transport_20261026_027"]
        self.assertIn(n("تَقَاطُعٌ"), wheel["meaning_ar"])
        self.assertIn(n("كُرْسِيٍّ دَوَّارٍ"), "".join(wheel["examples_ar"]))
        self.assertNotEqual(ids["ind_noun_health_20261025_043"]["arabic"], wheel["arabic"])
        for id in ("l1u3_010", "semantic_polysemy_20261025_033", "ind_noun_community_20261026_125"):
            e = ids[id]
            self.assertEqual(e["source_provenance"]["continuation_printed_page"], 145)
            self.assertIn(n("إِذَا جَاءَ دَوْرُكَ"), "".join(e["examples_ar"]))
        self.assertIn(n("لَافَقَارِيَّةٌ"), ids["bayna_print144_20261213_018"]["meaning_ar"])
