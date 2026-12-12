import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed96TailTest(unittest.TestCase):
    def test_right_ordinals_preserve_end_index_and_exact_quran_boundaries(self):
        rows = [
            get("entries_bayna_textbook_v1u4_20261209.json", "bayna_textbook_v1u4_009"),
            get("entries_bayna_textbook_v1u6_20261209.json", "bayna_textbook_v1u6_010"),
            get("entries_bayna_textbook_v1u4_20261209.json", "bayna_textbook_v1u4_010"),
        ]
        for r, position in zip(rows, (9,10,10)):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (96,100))
            self.assertEqual(r["book_references"][0]["printed_glossary_position"], position)
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertEqual(rows[0]["source_provenance"]["quran_references"], ["36:14", "5:73"])
        self.assertTrue(rows[0]["examples_ar"][1].startswith(N("لَقَدْ كَفَرَ الَّذِينَ قَالُوا")))
        self.assertTrue(rows[1]["examples_ar"][0].endswith(N("وَثَامِنُهُمْ كَلْبُهُمْ")))
        self.assertTrue(rows[2]["examples_ar"][0].endswith(N("إِذْ هُمَا فِي الْغَارِ")))

    def test_left_uses_reported_date_and_retains_derived_and_anatomical_distinctions(self):
        rows = [
            get("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_154"),
            get("entries_bayna_textbook_v1u14_20261209.json", "bayna_textbook_v1u14_009"),
            get("entries_bayna_textbook_v4u01_20261210.json", "bayna_textbook_v4u01_026"),
            get("entries_bayna_print96_20261212.json", "bayna_print96_20261212_011"),
            get("entries_bayna_textbook_v3u14_20261207.json", "bayna_textbook_v3u14_027"),
            get("entries_bayna_print96_20261212.json", "bayna_print96_20261212_013"),
        ]
        for r in rows:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (96,100))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertTrue(rows[1]["examples_ar"][0].startswith(N("يُقَالُ إِنَّ")))
        self.assertEqual(rows[2]["source_provenance"]["quran_reference"], "8:45")
        self.assertEqual(rows[3]["source_provenance"]["quran_reference"], "9:46")
        self.assertEqual(rows[4]["source_provenance"]["printed_plural"], N("أَثْدَاءٌ"))
        self.assertEqual(rows[4]["book_references"][0]["printed_glossary_position"], 27)
        self.assertIn(N("الْمَشِيمَةِ"), rows[4]["usage_note_ar"])
