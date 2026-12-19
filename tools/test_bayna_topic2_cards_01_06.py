import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Topic2FirstCards(unittest.TestCase):
    def test_examples_are_tagged_and_original_ids_remain(self):
        main = "entries.json"
        files = [main, main, "entries_bayna_print39_20261207.json",
                 main, main, "entries_bayna_textbook_v1u2_20261208.json"]
        ids = ["demo13", "l1u2_016", "bayna_print39_20261207_009",
               "l1u2_025", "demo12", "bayna_textbook_v1u2_006"]
        lessons = [33, 31, 31, 33, 29, 32]
        cards = []
        for pos, (file, stable_id, lesson) in enumerate(zip(files, ids, lessons), 1):
            rows = json.loads((Path("assets/data") / file).read_text())["entries"]
            row = next(r for r in rows if r["id"] == stable_id)
            link = next(r for r in row["book_references"] if
                        (r["book"], r["chapter"]) == (1, 2))
            self.assertEqual(link["printed_glossary_position"], pos)
            self.assertEqual(link["printed_lesson_page"], lesson)
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
            self.assertEqual(row["antonyms"], [])
            cards.append(row)
        father, son, girl, adhan, family, takbir = cards
        self.assertIn("printed_quran_excerpt", father["example_evidence"])
        self.assertTrue(any("sura57-aya27" in src for src in son["sources"]))
        self.assertFalse(any("sura2-aya87" in src for src in son["sources"]))
        self.assertIn(normalize("NFC", "اِبْنَتَيْنِ"), " ".join(girl["grammar"]))
        self.assertIn("printed_source_example", adhan["example_evidence"])
        self.assertIn(normalize("NFC", "أَسِرَّةٍ"), family["usage_note_ar"])
        self.assertIn("textbook_source_example", takbir["example_evidence"])
        self.assertNotIn("source_provenance", takbir)
