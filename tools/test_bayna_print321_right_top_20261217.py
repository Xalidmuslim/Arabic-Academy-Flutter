import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage321RightTop(unittest.TestCase):
    def test_roasting_headword_uses_ya_and_not_a_generic_cooking_term(self):
        name = "entries_bayna_print321_right_top_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{name}", m["files"])
        x = entry(name, "bayna_print321_right_top_20261217_1301")
        self.assertEqual(x["arabic"], unicodedata.normalize("NFC", "مَشْوِيٌّ"))
        self.assertEqual(x["examples_ar"], [unicodedata.normalize("NFC", "أُفَضِّلُ اللَّحْمَ مَشْوِيًّا.")])
        self.assertIn("اسم مفعول", "".join(c for c in unicodedata.normalize("NFD", x["grammar"][0]) if not unicodedata.combining(c)))
        self.assertEqual(x["source_provenance"]["pdf_page"], 324)

    def test_exact_printed_quran_excerpt_and_contextual_illustration(self):
        x = entry("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_002")
        self.assertEqual(x["examples_ar"][3], unicodedata.normalize("NFC", "وَعِبَادُ الرَّحْمَٰنِ الَّذِينَ يَمْشُونَ عَلَى الْأَرْضِ هَوْنًا"))
        self.assertEqual(x["example_evidence"][3], "printed_quran_excerpt")
        self.assertEqual(x["source_provenance"]["quran_reference"], "25:63")
        self.assertEqual(x["source_provenance"]["contrasting_picture_caption"], "رَكِبَ")

    def test_advice_and_gait_are_distinct_with_stable_textbook_ids(self):
        refs = [
            ("entries_bayna_textbook_v2u08_20261210.json", "bayna_textbook_v2u08_041", "مَشْهُورٌ", 8),
            ("entries_level3_11_12.json", "l3u12_023", "مَشُورَةٌ", 12),
            ("entries_bayna_textbook_v3u13_20261210.json", "bayna_textbook_v3u13_061", "مِشْيَةٌ", 13),
        ]
        for f, id, label, chapter in refs:
            x = entry(f, id)
            self.assertEqual(x["arabic"], label)
            self.assertEqual(x["source_provenance"]["printed_page"], 321)
            self.assertTrue(any(r["chapter"] == chapter for r in x["book_references"]))
