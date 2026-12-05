import json
from pathlib import Path
import unicodedata
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets/data"


class RecheckPageEighteenPartTwo(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + ".json")).read_text())["entries"]}
        scans = index("entries_bayna_scan_verified_20261112", "id")
        restored = index("entries_bayna_print15_19_restored_20261121", "id")
        overlay = index("reviewed_articles_v1", "arabic")
        ledger = (ROOT / "docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv").read_text()
        for row, word, marker in [
            (restored["bayna_print15_19_restored_20261121_002"], "أَطْقُمٌ", "طَقْمَيْنِ"),
            (scans["bayna_scan_v1_402"], "أَطَلَّ", "أَطْلِلْ"),
            (scans["bayna_scan_v1_403"], "إِطْلَاقٌ", "سَرَاحِ"),
        ]:
            with self.subTest(word=word):
                self.assertEqual(row["arabic"], word)
                self.assertIn(unicodedata.normalize("NFC", marker), " ".join(row["grammar"]))
                self.assertEqual(row["examples_ar"], [x["ar"] for x in overlay[word]["examples"]])
                self.assertRegex(ledger, rf"{word}\t[^\n]*\t18/22\tyes\tchecked_2026-12-05\n")
