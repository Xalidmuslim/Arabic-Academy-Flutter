import json
import unittest
from pathlib import Path
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"
F = "entries_bayna_print375_right_middle_lexemes_20261217.json"

def rows(f):
    return json.loads((D / f).read_bytes())["entries"]

class Print375MiddleLexemesTest(unittest.TestCase):
    def test_keeps_anatomy_ids_and_separates_print_discrepancy(self):
        m = json.loads((D / "corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/" + F), 1)
        [w] = rows(F)
        self.assertEqual(w["arabic"], "وَتِينٌ")
        self.assertEqual(w["source_provenance"]["quran_reference"], "69:46")
        a = next(x for x in rows("entries_nouns_health_20261025.json") if x["id"] == "ind_noun_health_20261025_064")
        b = next(x for x in rows("entries_editorial_health_anatomy_20261027.json") if x["id"] == "editorial_health_anatomy_20261027_091")
        self.assertEqual(a["arabic"], b["arabic"])
        self.assertIn(normalize("NFC", "مَا يُعَلَّقُ بِهِ السَّيْفُ"), a["source_provenance"]["printed_gloss_disputed"])
        self.assertEqual(a["visual_verification"]["status"], "printed_form_verified_open_gloss_discrepancy")
        t = next(x for x in rows("entries_bayna_textbook_v3u07_20261210.json") if x["id"] == "bayna_textbook_v3u07_043")
        self.assertEqual(t["book_reference"]["printed_lesson_page"], 128)
        self.assertIn("كَانَ الْعَمَلُ يَسِيرُ عَلَى وَتِيرَةٍ وَاحِدَةٍ.", t["examples_ar"])
