import unittest

from test_bayna_print125_20261213 import all_rows, n


def left():
    return {e["source_provenance"]["printed_headword"]:e for e in all_rows()
            if e.get("source_provenance", {}).get("printed_page") == 129
            and e["source_provenance"].get("print_column") == "left"}


class Print129LeftAudit(unittest.TestCase):
    def test_exact_confirmed_heads_exclude_the_disputed_doubled_form(self):
        rows = left()
        a = "خَالِقٌ خَامِدٌ خَامِسٌ خَانَ خَبَّأَ خِبَاءٌ خَبَائِثُ"
        self.assertEqual(set(rows), set(map(n, a.split())))
        for e in rows.values():
            self.assertEqual(e["source_provenance"]["pdf_page"], 133)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_printed_cross_reference_and_scope(self):
        rows = left()
        self.assertEqual(rows[n("خَبَّأَ")]["id"], "editorial_verbs_home_20261025_071")
        self.assertEqual(rows[n("خَبَائِثُ")]["source_provenance"]["cross_reference"], n("خَبِيثَةٌ"))
        self.assertEqual(rows[n("خَالِقٌ")]["source_provenance"]["quran_reference"], "59:24; 23:14")
        self.assertEqual(rows[n("خَامِدٌ")]["id"], "bayna_textbook_v4u12_021")
        self.assertIn(n("مَيِّتٌ"), " ".join(rows[n("خَامِدٌ")]["additional_meanings_ar"]))
