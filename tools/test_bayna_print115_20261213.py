import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print115_20261213.json"

class Printed115Test(unittest.TestCase):
    def test_past_verb_and_adjective_have_distinct_ids(self):
        verb = get(PAGE, "bayna_print115_20261213_001")
        adj = get("entries_adjectives_character_20261025.json", "ind_adjective_character_20261025_030")
        self.assertEqual(N(verb["arabic"]), N("حَذِرَ"))
        self.assertEqual(N(adj["arabic"]), N("حَذِرٌ"))
        self.assertEqual((verb["source_provenance"]["printed_page"], verb["source_provenance"]["pdf_page"]), (115, 119))

    def test_printed_harisa_does_not_replace_textbook_harasa(self):
        v = get(PAGE, "bayna_print115_20261213_018")
        existing = get("entries_bayna_textbook_v3u02_20261210.json", "bayna_textbook_v3u02_020")
        self.assertEqual(N(v["arabic"]), N("حَرِصَ"))
        self.assertEqual(N(existing["arabic"]), N("حَرَصَ"))
        self.assertEqual(v["source_provenance"]["quran_reference"], "12:103")

    def test_letter_has_tail_on_next_page_without_losing_old_meanings(self):
        row = get("entries_level2_07_08.json", "l2u07_003")
        p = row["source_provenance"]
        self.assertEqual((p["printed_page"],p["pdf_page"],p["continuation_printed_page"],p["continuation_pdf_page"]),(115,119,116,120))
        meanings = " ".join(row["additional_meanings_ar"])
        for word in ("اللَّهْجَةُ", "طَرَفُ", "النَّحْوِ"):
            self.assertIn(N(word),meanings)
