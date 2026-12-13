import unittest

from test_bayna_print125_20261213 import all_rows, n


def left_rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 130
            and e["source_provenance"].get("print_column") == "left"]


class Print130LeftAudit(unittest.TestCase):
    def test_exact_headwords_and_page(self):
        rows = left_rows()
        heads = "خِتَانٌ خَتَمَ خَجِلَ خَدٌّ خَدَعَ خُدْعَةٌ خَدَمَ خَدَمٌ خِدْمَةٌ خَذَلَ"
        self.assertEqual(set(map(n, heads.split())), {e["source_provenance"]["printed_headword"] for e in rows})
        for row in rows:
            self.assertEqual(row["source_provenance"]["pdf_page"], 134)
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))

    def test_stable_ids_and_the_printed_cross_references(self):
        rows = {e["id"]:e for e in left_rows()}
        self.assertEqual(rows["l1u3_039"]["arabic"], n("خَدَمَ"))
        self.assertEqual(rows["l1u3_011"]["source_provenance"]["cross_reference"], n("خَدَمَ"))
        self.assertIn("Ibn Hibban 1183", rows["bayna_textbook_v4u10_017"]["source_provenance"]["hadith_reference"])
        self.assertTrue(any("who.int/" in x for x in rows["bayna_textbook_v4u10_017"]["sources"]))
        a = {e["source_provenance"]["printed_headword"]:e for e in rows.values()}
        self.assertEqual(a[n("خَدَمٌ")]["source_provenance"]["cross_reference"], n("خَادِمٌ"))
        self.assertEqual(a[n("خُدْعَةٌ")]["source_provenance"]["cross_reference"], n("خَدَعَ"))
