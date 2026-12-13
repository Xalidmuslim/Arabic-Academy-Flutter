import unittest
from test_bayna_print125_20261213 import all_rows, n


def left_rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 141
            and e["source_provenance"].get("print_column") == "left"]


class Print141LeftAudit(unittest.TestCase):
    def test_exact_printed_left_column(self):
        expected = "دُرُوسٌ دُرُوعٌ دَرَى دُسْتُورٌ دَسَّ دَسَمٌ دَعَا دُعَاءٌ دُعَابَةٌ دَعَمَ"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in left_rows()}, set(map(n, expected.split())))
        for e in left_rows():
            self.assertEqual(e["source_provenance"]["pdf_page"], 145)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_crossrefs_and_article_continued_on_142(self):
        by_id = {e["id"]: e for e in left_rows()}
        self.assertEqual(by_id["bayna_print141_20261213_007"]["source_provenance"]["cross_reference"], n("دَرْسٌ"))
        self.assertEqual(by_id["bayna_print141_20261213_008"]["source_provenance"]["cross_reference"], n("دِرْعٌ"))
        self.assertEqual(by_id["l2u13_030"]["source_provenance"]["continuation_printed_page"], 142)
        self.assertIn(n("دَعْوَةٌ"), by_id["l2u11_031"]["grammar"][0])
        self.assertIn(n("دُعَاءٌ"), by_id["l2u11_031"]["grammar"][0])
