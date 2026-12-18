import json
import unittest
from pathlib import Path
from unicodedata import normalize


class BaynaPrinted380TailTest(unittest.TestCase):
    def test_printed_witnesses_and_preserved_card_links(self):
        root = Path(__file__).resolve().parents[1]
        files = json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]
        rows = {}
        for name in files:
            raw = json.loads((root / name).read_text())
            rows.update((r["id"], r) for r in (raw if isinstance(raw, list) else raw["entries"]))
        for index, arabic in ((1967, "وَطِئَ"), (1968, "وَطِيدٌ"), (1969, "وِعَاءٌ"), (1970, "وَعْثَاءُ")):
            card = rows[f"bayna_print380_left_tail_20261218_{index}"]
            self.assertEqual(card["arabic"], normalize("NFC", arabic))
            self.assertEqual(card["source_provenance"]["pdf_page"], 383)
        verb = rows["bayna_print380_left_tail_20261218_1967"]
        self.assertEqual(verb["source_provenance"]["hadith_reference"], "Abu Dawud 385–386: print word-order variant")
        self.assertIn(normalize("NFC", "إِذَا وَطِئَ الْأَذَى أَحَدُكُمْ بِنَعْلِهِ فَإِنَّ التُّرَابَ لَهُ طَهُورٌ."),
                      verb["examples_ar"])
        self.assertEqual(rows["bayna_print380_left_tail_20261218_1969"]["source_provenance"]["quran_reference"], "12:76")
        for ident, page in (("l1u8_029", 125), ("bayna_textbook_v3u07_044", 128)):
            self.assertTrue(any(ref.get("printed_lesson_page") == page for ref in rows[ident]["book_references"]))
            self.assertEqual(rows[ident]["source_provenance"]["printed_page"], 380)
        self.assertIn("editorial_verbs_social_20261025_108", rows)
