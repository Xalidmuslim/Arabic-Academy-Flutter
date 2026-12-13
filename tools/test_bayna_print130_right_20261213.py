import unittest

from test_bayna_print125_20261213 import all_rows, n


def right_rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 130
            and e["source_provenance"].get("print_column") == "right"]


class Print130RightAudit(unittest.TestCase):
    def test_exact_printed_heads_with_pdf_134_and_traceable_examples(self):
        rows = right_rows()
        heads = "خَبَّازٌ خَبَرٌ خَبَرَ خُبَرَاءُ خِبْرَةٌ خُبْزٌ خَبَزَ خَبِيثٌ خَبِيثَةٌ خَبِيرٌ"
        self.assertEqual(set(map(n, heads.split())), {e["source_provenance"]["printed_headword"] for e in rows})
        for row in rows:
            self.assertEqual(row["source_provenance"]["pdf_page"], 134)
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))

    def test_homographs_and_prior_ids_and_page_crossing(self):
        rows = {e["id"]:e for e in right_rows()}
        self.assertEqual(rows["l1u5_009"]["arabic"], n("خُبْزٌ"))
        self.assertEqual(rows["bayna_textbook_v4u06_015"]["arabic"], n("خَبَزَ"))
        self.assertIn(n("الْمُبْتَدَأِ"), rows["ind_noun_education_20261025_135"]["meaning_ar"])
        self.assertIn(n("نَبَأٌ"), " ".join(rows["ind_noun_education_20261025_135"]["additional_meanings_ar"]))
        self.assertTrue(rows["l3u06_006"]["source_provenance"]["senses_continue_in_left_column"])
        self.assertIn(n("لِإِصْلَاحِ الْحَالَةِ"), " ".join(rows["l3u06_006"]["examples_ar"]))
        for p in (e for e in all_rows() if e["arabic"] == n("خَبْزٌ")):
            self.assertNotEqual(p.get("source_provenance", {}).get("printed_page"), 130)
