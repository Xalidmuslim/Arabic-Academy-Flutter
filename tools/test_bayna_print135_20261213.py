import unittest

from test_bayna_print125_20261213 import all_rows, n


def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 135]


class Print135Audit(unittest.TestCase):
    def test_exact_printed_headwords_and_columns(self):
        heads = {
            "right": "خَلَاءٌ خَلَاصٌ خُلَاصَةٌ خَلَّاطٌ خِلَافٌ خِلَافَةٌ خِلَالٌ خَلَايَا خَلَدَ",
            "left": "خَلَصَ خَلَعَ خَلَفَ خُلْفٌ خُلَفَاءُ خُلُقٌ خَلْقٌ خَلَقَ خَلَلٌ",
        }
        records = rows()
        for col, expected in heads.items():
            selected = [e for e in records if e["source_provenance"]["print_column"] == col]
            self.assertEqual({e["source_provenance"]["printed_headword"] for e in selected}, set(map(n, expected.split())))
            for e in selected:
                self.assertEqual(e["source_provenance"]["pdf_page"], 139)
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_index_id_preservation_and_mixed_print_witnesses(self):
        records = {e["id"]: e for e in rows()}
        self.assertIn("bayna_textbook_v3u14_038",records)
        self.assertEqual(records["bayna_textbook_v2u05_032"]["source_provenance"]["printed_headword"], n("خِلَالٌ"))
        self.assertEqual(records["bayna_print135_20261213_018"]["source_provenance"]["continued_on_printed_page"], 136)
        self.assertIn(n("وَأَخْلِفْ لِي"), records["bayna_print135_20261213_012"]["source_provenance"]["reported_quotation_variant_note_ar"])
        self.assertIn(n("وَاخْلُفْنِي"), records["bayna_print135_20261213_012"]["source_provenance"]["reported_quotation_variant_note_ar"])
        self.assertNotIn("bayna_textbook_v1u10_018", records)
