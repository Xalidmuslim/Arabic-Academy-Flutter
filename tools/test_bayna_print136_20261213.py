import unittest

from test_bayna_print125_20261213 import all_rows, n


def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 136]


class Print136Audit(unittest.TestCase):
    def test_exact_printed_headwords_and_columns(self):
        heads = {
            "right": "خَلْوَةٌ|خَلِيَّةٌ|خَلِيجٌ|خَلِيفَةٌ|خَلِيقَةٌ|خِمَاصٌ",
            "left": "خَمْرٌ|خَمْسٌ|خَمْسَةَ عَشَرَ|خَمْسُونَ|خَمِيسٌ|خَنْدَقٌ|خِنْزِيرٌ",
        }
        records = rows()
        for col, expected in heads.items():
            selected = [e for e in records if e["source_provenance"]["print_column"] == col]
            self.assertEqual({e["source_provenance"]["printed_headword"] for e in selected}, set(map(n, expected.split("|"))))
            for e in selected:
                self.assertEqual(e["source_provenance"]["pdf_page"], 140)
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_old_ids_and_named_source_scope(self):
        records = {e["id"]: e for e in rows()}
        self.assertIn("bayna_textbook_v3u08_025", records)
        self.assertIn(n("خَلَائِقُ"), records["bayna_print136_20261213_005"]["grammar"][0])
        self.assertIn(n("خُلَفَاءُ"), records["bayna_textbook_v3u08_025"]["grammar"][0])
        self.assertEqual(records["bayna_print136_20261213_013"]["source_provenance"]["quran_reference"], "2:173")
        self.assertTrue(records["bayna_print136_20261213_013"]["source_provenance"]["root_analysis_disputed"])
        self.assertNotIn("bayna_print135_20261213_018", records)
        self.assertNotIn("bayna_textbook_v1u1_016", records)
        self.assertEqual(records["ind_noun_health_20261025_082"]["example_evidence"][0], "printed_source_example")
