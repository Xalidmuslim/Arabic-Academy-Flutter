import json
import unittest
from pathlib import Path
import unicodedata as U

P = Path(__file__).resolve().parents[1] / "assets/data"


def read(f):
    return json.loads((P / f).read_text())["entries"]


class PrintedPage63OpeningTest(unittest.TestCase):
    def test_scoped_updates(self):
        new = read("entries_bayna_print63_20261207.json")
        self.assertEqual([x["arabic"] for x in new[:4]], ["بِ", "بُؤْسٌ", "بِئْسَ", "بَاءَ"])
        old = [next(x for x in read(f) if x["id"] == id_) for f, id_ in [
            ("entries_level3_13_14.json", "l3u14_005"),
            ("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_157"),
        ]]
        for x in new[:4] + old:
            self.assertEqual(x["source_provenance"]["printed_page"], 63)
            self.assertEqual(x["source_provenance"]["pdf_page"], 67)
            self.assertEqual(len(x["examples_ar"]), len(x["example_evidence"]))
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in new[:4] + old],
                         [1, 1, 1, 2, 1, 1])
        self.assertIn(U.normalize("NFC", "يَسْتَخْرِجُ الْفَلَّاحُ الْمَاءَ مِنَ الْبِئْرِ."), old[0]["examples_ar"])
        self.assertIn(U.normalize("NFC", "سَحَبَ الْعَامِلُ الْمَاءَ مِنَ الْبِئْرِ."), old[1]["examples_ar"])

    def test_p63_seller_door_courtyard_and_researcher(self):
        old = {e["id"]: e for e in read("entries.json")}
        new = {e["id"]: e for e in read("entries_bayna_print63_20261207.json")}
        cards = [old["l1u9_015"], old["demo3"], new["bayna_print63_20261207_005"], old["l2u05_004"]]
        for c, heading in zip(cards, ("بَائِع", "بَاب", "بَاحَة", "بَاحِث")):
            self.assertEqual(c["source_provenance"]["printed_headword"], U.normalize("NFC", heading))
            self.assertEqual(c["source_provenance"]["pdf_page"], 67)
            self.assertEqual(c["source_provenance"]["printed_page"], 63)
            self.assertEqual(c["example_evidence"].count("printed_source_example"), 1)
            self.assertEqual(len(c["example_evidence"]), len(c["examples_ar"]))
        self.assertIn("مُشْتَرٍ", " ".join(old["l1u9_015"]["antonyms"]))
        self.assertIn(U.normalize("NFC", "مِنْ أَبْوَابٍ مُتَفَرِّقَةٍ"), " ".join(old["demo3"]["examples_ar"]))
        self.assertTrue(old["l2u05_004"]["book_references"])

    def test_p63_final_six_keep_old_lesson_and_exact_printed_examples(self):
        new = read("entries_bayna_print63_20261207.json")
        self.assertEqual([x["arabic"] for x in new[5:]], [
            "بَاخِرَةٌ", "بَادِئٌ", "بَادَرَ", "بَاذِنْجَانٌ", U.normalize("NFC", "بَارٌّ"),
        ])
        verb = next(x for x in read("entries_bayna_textbook_v3u14_20261207.json")
                    if x["id"] == "bayna_textbook_v3u14_015")
        self.assertEqual(verb["book_reference"]["printed_glossary_position"], 15)
        self.assertEqual(verb["source_provenance"]["printed_page"], 63)
        self.assertEqual(verb["book_reference"]["printed_lesson_page"], 313)
        for card, number in zip(new[5:] + [verb], [0, 1, 1, 1, 2, 1]):
            self.assertEqual(card["visual_verification"]["pdf_page"], 67)
            self.assertEqual(card["example_evidence"].count("printed_source_example"), number)
            self.assertEqual(len(card["example_evidence"]), len(card["examples_ar"]))
        self.assertIn("كِرَامٍ بَرَرَةٍ.", new[-1]["examples_ar"])
