import json
from pathlib import Path
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
F = "entries_bayna_print374_left_top_20261217.json"


def rows(name):
    return json.loads((D / name).read_bytes())["entries"]


class Print374LeftTopTest(unittest.TestCase):
    def test_left_top_print_sources_and_stable_textbook_ids(self):
        m = json.loads((D / "corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/" + F), 1)
        self.assertEqual([r["arabic"] for r in rows(F)], ["وَاكَبَ", "وَالٍ"])
        targets = [(f, i, q) for f, i, q in (
            ("entries_bayna_textbook_v3u10_20261210.json", "bayna_textbook_v3u10_053", None),
            ("entries.json", "l1u2_003", "90:3"), ("entries.json", "l1u2_004", "2:233"))]
        for f, i, q in targets:
            r = next(row for row in rows(f) if row["id"] == i)
            self.assertTrue(r["book_references"])
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (374, 377, "left"))
            self.assertEqual(p.get("quran_reference"), q)
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
            if q:
                label = "printed_quran_full_verse" if q == "90:3" else "printed_quran_excerpt"
                self.assertEqual(r["example_evidence"].count(label), 1)
