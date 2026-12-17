import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"
F = "entries_bayna_print375_left_top_20261217.json"
def rows(f):
    return json.loads((D / f).read_bytes())["entries"]

class Print375LeftTopTest(unittest.TestCase):
    def test_headword_citation_and_existing_textbook_links(self):
        m = json.loads((D / "corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/" + F), 1)
        [w] = rows(F)
        self.assertEqual(w["arabic"], "وَثَنٌ")
        self.assertEqual(w["source_provenance"]["quran_reference"], "22:30")
        for f,i,pg in (
            ("entries_level4_draft_05_06.json","l4draft06_028",47),
            ("entries_bayna_textbook_v2u01_20261209.json","bayna_textbook_v2u01_067",7),
            ("entries.json","l1u5_002",110),
        ):
            r = next(x for x in rows(f) if x["id"]==i)
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"],p["pdf_page"],p["print_column"]),(375,378,"left"))
            self.assertTrue(any(ref.get("printed_lesson_page")==pg for ref in r["book_references"]))
            self.assertEqual(len(r["examples_ar"]),len(r["example_evidence"]))
