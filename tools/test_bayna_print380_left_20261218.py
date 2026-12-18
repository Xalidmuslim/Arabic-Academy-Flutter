import json
import unittest
from pathlib import Path
from unicodedata import normalize


class BaynaPrintedWadhaLeftTest(unittest.TestCase):
    def test_printed_cross_reference_and_enrichment_keep_identities(self):
        root = Path(__file__).resolve().parents[1]
        files = json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]
        rows = {}
        for name in files:
            raw = json.loads((root / name).read_text())
            rows.update((r["id"], r) for r in (raw if isinstance(raw, list) else raw["entries"]))
        plural = rows["bayna_print380_left_top_20261218_1965"]
        need = rows["bayna_print380_left_top_20261218_1966"]
        self.assertEqual(plural["source_provenance"]["cross_reference_to"], "وَطْوَاطٌ")
        self.assertEqual(need["source_provenance"]["quran_reference"], "33:37")
        self.assertEqual(need["example_evidence"][-1], "printed_quran_excerpt")
        for ident in ("editorial_communication_20261025_020", "bayna_textbook_v3u09_052", "l3u03_007"):
            self.assertEqual(rows[ident]["source_provenance"]["printed_page"], 380)
            self.assertEqual(rows[ident]["example_evidence"][-1], "printed_source_example")
        for ident, page in (("bayna_textbook_v3u09_052", 207), ("l3u03_007", 129)):
            self.assertTrue(any(ref.get("printed_lesson_page") == page
                                for ref in rows[ident]["book_references"]))
        self.assertIn(normalize("NFC", "أَعْجَبَ الْقَارِئَ وُضُوحُ الشَّرْحِ."),
                      rows["editorial_communication_20261025_020"]["examples_ar"])
