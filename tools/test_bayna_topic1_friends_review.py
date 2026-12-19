import json
import unicodedata
import unittest
from pathlib import Path


class Topic1FriendReviewTests(unittest.TestCase):
    def test_examples_are_distinguished_and_ids_preserved(self):
        def n(text):
            return unicodedata.normalize("NFC", text)
        rows = {e["id"]: e for e in json.loads(
            Path("assets/data/entries.json").read_text())["entries"]}
        him, her = rows["demo11"], rows["level1_topic1_018"]
        for pos, entry in [(18, him), (19, her)]:
            self.assertEqual(entry["book_references"][0]["printed_glossary_position"], pos)
            self.assertEqual(entry["book_references"][0]["printed_lesson_page"], 7)
            self.assertEqual(entry["additional_meanings_ar"], [])
            self.assertEqual(len(entry["examples_ar"]), len(entry["example_evidence"]))
            self.assertIn(n("عَدُوٌّ"), entry["antonyms"][0])
        self.assertIn(n("صُدَقَاءُ"), " ".join(him["grammar"]))
        self.assertIn(n("صَدِيقَتَيْنِ"), " ".join(her["grammar"]))
        self.assertNotIn("source_provenance", her)
        self.assertEqual(him["example_evidence"][1], "printed_quran_full_verse")
        self.assertEqual(set(her["example_evidence"]), {"editorial_example_i3rab_reviewed"})

        # These rows merge into the published article; they must not invent
        # new senses by repeating the same meaning in different words.
        for file, stable_id in [
            ("entries_daily_society_20261025.json", "editorial_daily_society_20261025_006"),
            ("entries_level3_15_16.json", "l3u15_026"),
        ]:
            merged = next(e for e in json.loads(
                (Path("assets/data") / file).read_text())["entries"]
                if e["id"] == stable_id)
            self.assertEqual(merged["meaning_ar"], him["meaning_ar"])
            self.assertEqual(merged["grammar"], him["grammar"])
            self.assertEqual(merged["example_evidence"], ["editorial_example_i3rab_reviewed"])
