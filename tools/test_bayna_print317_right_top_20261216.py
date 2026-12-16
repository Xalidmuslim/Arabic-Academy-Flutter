import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage317RightTop(unittest.TestCase):
    def test_cause_headword_has_separate_taught_example(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        name = "entries_bayna_print317_right_top_20261216.json"
        self.assertIn(f"assets/data/{name}", manifest["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مُسَبِّبٌ"])
        cause = rows[0]
        self.assertEqual(cause["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertIn("https://www.who.int/ar/news-room/fact-sheets/detail/tobacco", cause["sources"])
        self.assertIn("لَا يَلْزَمُ أَنْ يَكُونَ أَوَّلَ سَبَبٍ", cause["usage_note_ar"])

    def test_old_headwords_and_sources_preserved(self):
        reply = entry("entries_bayna_textbook_v2u16_20261210.json", "bayna_textbook_v2u16_048")
        self.assertIn("نَادَيْتُ وَلَكِنْ لَا مُسْتَجِيبَ لِدَعْوَتِي.", reply["examples_ar"])
        self.assertEqual(reply["book_references"][0]["chapter"], 16)
        impossible = entry("entries_adjectives_cognition_20261025.json", "ind_adjective_cognition_20261025_074")
        self.assertEqual((impossible["source_provenance"]["printed_page"], impossible["source_provenance"]["pdf_page"]), (317, 320))
        self.assertIn("مِنَ الْمُسْتَحِيلِ أَنْ يَحْدُثَ ذَلِكَ.", impossible["examples_ar"])
