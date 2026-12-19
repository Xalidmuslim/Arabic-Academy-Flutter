import json
from pathlib import Path
import unittest
from unicodedata import normalize


class Topic2NextCards(unittest.TestCase):
    def test_scoped_headwords_have_reviewed_examples_and_original_positions(self):
        main = "entries.json"
        topic = "entries_bayna_textbook_v1u2_20261208.json"
        witnesses = [
            (main, "l1u4_033", 32, "textbook_source_example"),
            (main, "demo14", 33, "printed_quran_excerpt"),
            ("entries_bayna_print37_20261206.json", "bayna_print37_20261206_012", 32, "textbook_source_example"),
            ("entries_bayna_print38_20261206.json", "bayna_print38_20261206_014", 32, "textbook_source_example"),
            (topic, "bayna_textbook_v1u2_011", 35, "editorial_example_i3rab_reviewed"),
            (main, "l1u2_034", 32, "textbook_source_example"),
            (topic, "bayna_textbook_v1u2_013", 35, "editorial_example_i3rab_reviewed"),
        ]
        for number, (filename, stable_id, lesson, evidence) in enumerate(witnesses, 7):
            with self.subTest(stable_id=stable_id):
                corpus = json.loads((Path("assets/data") / filename).read_text())
                card = next(x for x in corpus["entries"] if x["id"] == stable_id)
                link = next(x for x in card["book_references"] if
                            x["book"] == 1 and x["chapter"] == 2)
                self.assertEqual((link["printed_glossary_position"], link["printed_lesson_page"]),
                                 (number, lesson))
                self.assertEqual(len(card["examples_ar"]), len(card.get("example_evidence", ())))
                self.assertIn(evidence, card["example_evidence"])
                self.assertEqual(card["antonyms"], [])
                self.assertEqual(len(card["arabic"].split()), 1)
                for key in ("arabic", "meaning_ar", "examples_ar", "usage_note_ar"):
                    for value in (card[key] if isinstance(card[key], list) else [card[key]]):
                        self.assertEqual(value, normalize("NFC", value))
                        self.assertNotRegex(value, "[А-Яа-яЁё]")
