import json
import unittest
from pathlib import Path


class Printed383RemainingHeadwordsTest(unittest.TestCase):
    def test_source_and_lexical_distinctions(self):
        root = Path(__file__).resolve().parents[1]
        rows = {}
        for file in json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]:
            doc = json.loads((root / file).read_text())
            rows.update((r["id"], r) for r in (doc if isinstance(doc, list) else doc["entries"]))
        group = [(f"bayna_print383_right_tail_20261218_{n}", a)
                 for n, a in enumerate(("وَمَضَ", "وَمْضَةٌ", "وَنَى"), 1999)]
        group += [(f"bayna_print383_left_20261218_{n}", a)
                  for n, a in enumerate(("وَهَبَ", "وَهْلَةٌ", "وَهْمٌ", "وَهَنَ", "وَيْحٌ"), 2002)]
        group += [("bayna_textbook_v4u02_067", "وَيْلٌ")]
        for ident, lemma in group:
            row = rows[ident]
            self.assertEqual(row["arabic"], lemma)
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (383, 385))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        p = rows[group[0][0]]["source_provenance"]
        self.assertEqual((p["printed_imperfect_skeleton"], p["imperfect_editorial"]), ("يومِضُ", "يَمِضُ"))
        self.assertEqual(rows[group[-1][0]]["source_provenance"]["quran_reference"], "83:1")
