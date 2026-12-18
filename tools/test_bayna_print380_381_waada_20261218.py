import json
import unittest
from pathlib import Path
from unicodedata import normalize


class BaynaPrinted381StartTest(unittest.TestCase):
    def test_promise_and_admonition_keep_old_ids(self):
        root = Path(__file__).resolve().parents[1]
        files = json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]
        rows = {}
        for name in files:
            raw = json.loads((root / name).read_text())
            rows.update((r["id"], r) for r in (raw if isinstance(raw, list) else raw["entries"]))
        for ident, page, verse in (("l1u15_022", 380, "48:20"), ("bayna_textbook_v3u13_066", 381, "31:13")):
            e = rows[ident]
            self.assertEqual(e["source_provenance"]["printed_page"], page)
            self.assertEqual(e["source_provenance"]["quran_reference"], verse)
            self.assertEqual(e["example_evidence"][-1], "printed_quran_excerpt")
        self.assertIn("editorial_verbs_social_20261025_017", rows)
        for idx, term in ((1971, "وَعَى"), (1972, "وَعِيدٌ"), (1973, "وَغْدٌ"), (1974, "وَغًى")):
            self.assertEqual(rows[f"bayna_print381_right_top_20261218_{idx}"]["arabic"], normalize("NFC", term))
