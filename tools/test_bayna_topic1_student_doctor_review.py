import json
import unicodedata
import unittest
from pathlib import Path


class Topic1StudentDoctorReviewTests(unittest.TestCase):
    def test_scoped_senses_and_witnesses(self):
        def n(text):
            return unicodedata.normalize("NFC", text)
        rows = {e["id"]: e for e in json.loads(
            Path("assets/data/entries_bayna_textbook_v1u1_20261208.json")
            .read_text())["entries"]}
        student, doctor = (rows[f"bayna_textbook_v1u1_0{i}"] for i in (20, 21))
        for pos, entry in [(20, student), (21, doctor)]:
            link = entry["book_references"][0]
            self.assertEqual(link["printed_glossary_position"], pos)
            self.assertEqual(link["printed_lesson_page"], 7)
            self.assertEqual(entry["antonyms"], [])
            self.assertNotIn("source_provenance", entry)
            self.assertEqual(entry["example_evidence"],
                ["editorial_example_i3rab_reviewed"] * len(entry["examples_ar"]))
        self.assertIn(n("تِلْمِيذَةٌ"), student["synonyms"][0])
        self.assertIn(n("تَطْلُبُ"), student["additional_meanings_ar"][0])
        self.assertIn(n("دُكْتُورَةٌ"), doctor["synonyms"][0])
        self.assertIn(n("طَبَائِبُ"), doctor["usage_note_ar"])
        self.assertEqual(doctor["additional_meanings_ar"], [])
