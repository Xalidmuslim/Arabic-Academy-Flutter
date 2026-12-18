import json
import unittest
from pathlib import Path
from unicodedata import normalize


class BaynaPrinted381RightTailTest(unittest.TestCase):
    def test_shared_ids_and_distinct_delegation_headwords(self):
        root = Path(__file__).resolve().parents[1]
        files = json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]
        rows = {}
        for name in files:
            raw = json.loads((root / name).read_text())
            rows.update((r["id"], r) for r in (raw if isinstance(raw, list) else raw["entries"]))
        for ident in ("l2u03_030", "bayna_textbook_v3u07_045", "l2u16_038", "bayna_textbook_v3u12_063"):
            self.assertEqual(rows[ident]["source_provenance"]["printed_page"], 381)
        self.assertIn("l3u15_017", rows)
        for n, title in ((1975, "وَفَدَ"), (1976, "وَفْدٌ")):
            self.assertEqual(rows[f"bayna_print381_right_tail_20261218_{n}"]["arabic"], normalize("NFC", title))
        self.assertEqual(rows["bayna_print381_right_tail_20261218_1976"]["source_provenance"]["quran_reference"], "19:85")
        self.assertIn(normalize("NFC", "أُعْلِنَتْ وَفَاةُ الرَّئِيسِ لَيْلَةَ أَمْسِ."),
                      rows["bayna_textbook_v3u07_045"]["examples_ar"])
