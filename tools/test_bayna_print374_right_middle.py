import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"

class Print374MiddleTest(unittest.TestCase):
    def test_printed_examples_are_not_lesson_attributions(self):
        cases = (
            ("entries_adjectives_cognition_20261025.json", "ind_adjective_cognition_20261025_001", "شَرَحَ الْمُدَرِّسُ الدَّرْسَ شَرْحًا وَاضِحًا.", 1),
            ("entries_level3_01_02.json", "l3u02_032", "يُوَاظِبُ الطَّالِبُ عَلَى حُضُورِ الدُّرُوسِ.", 1),
            ("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_029", "هَذَا الثَّوْبُ لَا يُوَافِقُكَ.", 1),
        )
        for name, stable_id, example, refs in cases:
            with self.subTest(id=stable_id):
                d = json.loads((D / name).read_bytes())
                e = next(x for x in d["entries"] if x["id"] == stable_id)
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["print_segment"]), (374, 377, "right_middle"))
                self.assertEqual(e["example_evidence"][e["examples_ar"].index(normalize("NFC", example))], "printed_source_example")
                self.assertEqual(len(e["book_references"]), refs)
                self.assertTrue(e["synonyms"])
                self.assertTrue(e["antonyms"])
