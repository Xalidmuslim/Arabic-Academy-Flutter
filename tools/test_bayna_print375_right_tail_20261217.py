import json
import unittest
from pathlib import Path
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"
F = "entries_bayna_print375_right_tail_20261217.json"
def rows(f):
    return json.loads((D / f).read_bytes())["entries"]

class Print375RightTailTest(unittest.TestCase):
    def test_four_articles_keep_forms_and_ids_distinct(self):
        m = json.loads((D / "corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/" + F), 1)
        a, b = rows(F)
        self.assertEqual((a["arabic"], b["arabic"]), ("وَثَاقٌ", normalize("NFC", "وَثَّقَ")))
        self.assertEqual(a["source_provenance"]["quran_reference"], "47:4")
        self.assertEqual(len(b["additional_meanings_ar"]), 2)
        for f, i in (("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_009"),
                     ("entries_verbs_social_20261025.json", "editorial_verbs_social_20261025_036")):
            r = next(r for r in rows(f) if r["id"] == i)
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["print_column"]), (375, 378, "right"))
            self.assertEqual(r["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
