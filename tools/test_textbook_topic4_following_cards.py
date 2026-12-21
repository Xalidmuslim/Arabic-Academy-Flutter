import json
import re
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: normalize("NFC", s)


class Topic4FollowingCards(unittest.TestCase):
    def test_positions_11_to_15_keep_each_textbook_example_separate(self):
        for file, card_id, pos, lesson, al, witness, example in (
            ("entries.json", "l1u4_004", 11, 104, 263, 104, "لَا، أَذْهَبُ بِالْحَافِلَةِ."),
            ("entries.json", "demo26", 12, 104, 263, 104, "وَمَتَى تَذْهَبُ إِلَى الْمَدْرَسَةِ؟"),
            ("entries_bayna_textbook_v1u4_20261209.json", "bayna_textbook_v1u4_013", 13,
             111, 263, 273, "أَذْهَبُ فِي السَّاعَةِ الرَّابِعَةِ."),
            ("entries_bayna_textbook_v1u4_20261209.json", "bayna_textbook_v1u4_014", 14,
             106, 264, 106, "سَأَغْسِلُ الْمَلَابِسَ."),
            ("entries_bayna_textbook_v1u4_20261209.json", "bayna_textbook_v1u4_015", 15,
             104, 264, 104, "أَذْهَبُ السَّاعَةَ السَّابِعَةَ."),
        ):
            with self.subTest(id=card_id):
                e, = (c for c in json.loads((ROOT / file).read_text())["entries"]
                      if c["id"] == card_id)
                ref, = (b for b in e["book_references"] if b.get("book") == 1
                        and b.get("part") == 1 and b.get("chapter") == 4)
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"]),
                                 (pos, 257))
                self.assertEqual((ref["pdf_lesson_page"], ref["pdf_alphabetical_index_page"]),
                                 (lesson, al))
                self.assertIn(f".pdf#page={witness}", "".join(e["sources"]))
                sample, = (i for i, t in enumerate(e["examples_ar"]) if N(t) == N(example))
                self.assertEqual(e["example_evidence"][sample], "printed_textbook_example")
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
                self.assertEqual(bool(e["antonyms"]), pos == 12)
                if pos == 15:
                    self.assertNotIn("source_provenance", e)
                    self.assertEqual(e["related_forms_evidence"][0]["pdf_page"], 175)
                for s in [e["meaning_ar"], e["usage_note_ar"], *e["grammar"],
                          *e["examples_ar"], *e["synonyms"], *e["antonyms"]]:
                    self.assertIsNone(re.search(r"[А-Яа-яЁё]", s))
                    self.assertEqual(s, N(s))
