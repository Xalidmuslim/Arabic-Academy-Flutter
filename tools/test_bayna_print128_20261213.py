import unittest

from test_bayna_print125_20261213 import all_rows, n


def right_rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 128
            and e["source_provenance"].get("print_column") == "right"]


class Print128RightAuditTest(unittest.TestCase):
    def test_six_headwords_with_pdf_132_and_exact_example_provenance(self):
        rows = right_rows()
        heads = "خَائِفٌ خَائِنٌ خَاتَمٌ خَاتِمَةٌ خَادِمٌ خَارِجٌ"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        for e in rows:
            self.assertEqual(e["source_provenance"]["pdf_page"], 132)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))

    def test_ring_and_servant_do_not_replace_existing_senses(self):
        rows = {e["id"]: e for e in right_rows()}
        ring = rows["bayna_textbook_v4u11_018"]
        self.assertIn(n("خَاتَمِ النُّبُوَّةِ"), ring["meaning_ar"])
        self.assertEqual(ring["source_provenance"]["quran_reference"], "33:40")
        for ident in ("l4draft03_010", "ind_noun_technology_20261026_037"):
            e = rows[ident]
            self.assertIn(n("حَاسُوبٌ"), e["meaning_ar"])
            self.assertIn(n("بِخِدْمَةِ غَيْرِهِ"), " ".join(e["additional_meanings_ar"]))

    def test_continuation_does_not_duplicate_existing_adverb(self):
        noun = next(e for e in right_rows() if e["arabic"] == n("خَارِجٌ"))
        self.assertTrue(noun["source_provenance"]["senses_continue_in_left_column"])
        self.assertEqual(len(noun["additional_meanings_ar"]), 2)
        adv = next(e for e in all_rows() if e["id"] == "bayna_textbook_v1u10_017")
        self.assertEqual(adv["arabic"], n("خَارِجَ"))
        self.assertNotEqual(adv.get("source_provenance", {}).get("printed_page"), 128)

    def test_left_continues_after_outside_and_preserves_similar_lemmas(self):
        rows = [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 128
                and e["source_provenance"].get("print_column") == "left"]
        heads = "خَاشِعٌ خَاصٌّ خَاطِئٌ خَاطِبٌ خَاطَبَ خَاطِرٌ"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in rows}, set(map(n, heads.split())))
        a = {e["id"]:e for e in rows}
        self.assertEqual(a["l2u03_005"]["arabic"], n("خَاطِبٌ"))
        self.assertEqual(a["bayna_textbook_v4u11_019"]["arabic"], n("خَاطَبَ"))
        self.assertIn(n("غَيْرُ صَائِبٍ"), " ".join(a["bayna_textbook_v3u15_004"]["synonyms"]))
