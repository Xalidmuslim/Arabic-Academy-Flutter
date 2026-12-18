import unittest

from test_bayna_print377_right_20261218 import item, records


class Print378LeftMiddle(unittest.TestCase):
    def test_preserves_marking_id_and_distinguishes_three_neighboring_cards(self):
        sleepy, whisperer, whisper = records("entries_bayna_print378_left_middle_20261218.json")
        self.assertEqual([r["arabic"] for r in (sleepy, whisperer, whisper)], ["وَسِنَ", "وَسْوَاسٌ", "وَسْوَسَ"])
        self.assertEqual(sleepy["source_provenance"]["printed_quran_lexeme"], "سِنَةٌ")
        self.assertEqual(whisperer["source_provenance"]["quran_reference"], "114:4")
        self.assertEqual(whisper["source_provenance"]["quran_reference"], "7:20")
        mark = item("entries_bayna_textbook_v3u10_20261210.json", "bayna_textbook_v3u10_054")
        self.assertEqual(mark["book_reference"]["printed_lesson_page"], 227)
        self.assertEqual(mark["source_provenance"]["quran_reference"], "68:16")
        for card in (sleepy, whisperer, whisper, mark):
            p = card["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (378, 381, "left"))
            self.assertEqual(len(card["examples_ar"]), len(card["example_evidence"]))
