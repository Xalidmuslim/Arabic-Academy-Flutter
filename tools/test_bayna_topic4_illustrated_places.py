import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1] / "assets/data/entries.json"
WITNESSES = (
    ("demo1", "الْبَيْت", 73, 77),
    ("demo_new0", "الطَّبِيب", 214, 218),
    ("level1_topic1_016", "الْمُهَنْدِس", 344, 347),
    ("l1u3_005", "الشَّقَّة", 193, 197),
    ("l1u2_012", "الْعَمّ", 237, 242),
    ("l1u2_028", "الْمُصَلَّى", 322, 325),
    ("l1u2_027", "الْغُرْفَة", 245, 250),
    ("demo_new2", "الْمَطْبَخ", 323, 326),
    ("l1u2_026", "الْحَمَّام", 123, 127),
)


class Topic4IllustratedPlaces(unittest.TestCase):
    def test_existing_cards_record_standalone_labels_not_phrases(self):
        cards = {entry["id"]: entry for entry in json.loads(ROOT.read_text())["entries"]}
        for number, (wid, label, dictionary_print, dictionary_pdf) in enumerate(WITNESSES, 66):
            with self.subTest(id=wid):
                entry = cards[wid]
                refs = entry["book_references"]
                ref, = (r for r in refs if (r["book"], r["chapter"]) == (1, 4))
                self.assertEqual(ref["source_type"], "print_textbook_lesson_word")
                self.assertEqual((ref["part"], ref["index"]), (1, number))
                self.assertEqual((ref["printed_lesson_page"], ref["pdf_lesson_page"]), (90, 112))
                self.assertEqual(ref["printed_headword"], normalize("NFC", label))
                self.assertTrue(ref["source_url"].endswith("#page=112"))
                self.assertNotIn("printed_glossary_position", ref)
                self.assertTrue(any(r["chapter"] != 4 for r in refs))
                self.assertEqual(entry["source_provenance"]["printed_page"], dictionary_print)
                self.assertEqual(entry["visual_verification"]["pdf_page"], dictionary_pdf)
                self.assertEqual(len(entry["examples_ar"]), len(entry["example_evidence"]))
                for value in (entry["meaning_ar"], entry["usage_note_ar"], *entry["examples_ar"],
                              *entry["grammar"], *entry["synonyms"], *entry["antonyms"]):
                    self.assertEqual(normalize("NFC", value), value)
                    self.assertNotRegex(value, r"[А-Яа-яЁё]")
        self.assertIn(normalize("NFC", "حَمَّامٌ"), cards["l1u2_026"]["arabic"])
        self.assertNotIn("مَطْعَم", cards["demo_new2"]["meaning_ar"])
