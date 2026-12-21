import json
import re
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: normalize("NFC", s)


class Topic4NextCards(unittest.TestCase):
    def test_positions_4_to_10_keep_existing_ids_and_distinct_source_witnesses(self):
        for file, card_id, pos, lesson, index_page, evidence, selection, antonym in (
            ("entries_bayna_print37_20261206.json", "bayna_print37_20261206_008", 4, 111, 261,
             "heading", "الْأَوَّل", "آخِرٌ"),
            ("entries.json", "l1u8_028", 5, 108, 262,
             "example", "أُصَلِّي فِي الْمَسْجِدِ الْكَبِيرِ أَيْضًا.", None),
            ("entries_bayna_print63_20261207.json", "bayna_print63_20261207_001", 6, 104, 262,
             "example", "لَا، أَذْهَبُ بِالْحَافِلَةِ.", None),
            ("entries.json", "l1u11_027", 7, 104, 262,
             "example", "هَلْ تَنَامُ بَعْدَ الصَّلَاةِ؟", "قَبْلَ"),
            ("entries_level2_09_10.json", "l2u09_016", 8, 109, 262,
             "example", "أُشَاهِدُ التِّلْفَازَ.", None),
            ("entries_bayna_textbook_v1u4_20261209.json", "bayna_textbook_v1u4_009", 9, 111, 262,
             "heading", "الثَّالِث", None),
            ("entries_bayna_textbook_v1u4_20261209.json", "bayna_textbook_v1u4_010", 10, 111, 262,
             "heading", "الثَّانِي", None),
        ):
            with self.subTest(id=card_id):
                e, = (c for c in json.loads((ROOT / file).read_text())["entries"]
                      if c["id"] == card_id)
                ref, = (b for b in e["book_references"] if b.get("book") == 1
                        and b.get("part") == 1 and b.get("chapter") == 4)
                self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"]),
                                 (pos, 257))
                self.assertEqual(ref["pdf_lesson_page"], lesson)
                self.assertEqual(ref["pdf_alphabetical_index_page"], index_page)
                self.assertIn(f".pdf#page={index_page}", "".join(e["sources"]))
                self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
                if evidence == "heading":
                    self.assertEqual(N(ref["printed_lesson_label"]), N(selection))
                    self.assertNotIn("printed_textbook_example", e["example_evidence"])
                else:
                    self.assertEqual(N(e["examples_ar"][-1]), N(selection))
                    self.assertEqual(e["example_evidence"][-1], "printed_textbook_example")
                    self.assertIn(f".pdf#page={108 if pos == 8 else lesson}", "".join(e["sources"]))
                if antonym:
                    self.assertTrue(any(N(x).startswith(N(antonym)) for x in e["antonyms"]))
                else:
                    self.assertEqual(e["antonyms"], [])
                for s in [e["meaning_ar"], e["usage_note_ar"], *e["grammar"],
                          *e["examples_ar"], *e["synonyms"], *e["antonyms"]]:
                    self.assertIsNone(re.search(r"[А-Яа-яЁё]", s))
                    self.assertEqual(s, N(s))
