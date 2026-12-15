import json
import unicodedata
import unittest
from pathlib import Path


class Print207Test(unittest.TestCase):
    def test_scoped_roots_dialect_and_quote_bounds(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        def page(col):
            f = f"entries_bayna_print207_{col}_top_20261215.json"
            self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
            return obj(f)["entries"]
        right, left = page("right"), page("left")
        self.assertEqual([x["arabic"] for x in right], list(map(n, [
            "ضَأْنٌ", "ضَئِيلٌ", "ضَاءَ", "ضَائِقٌ", "ضَائِقَةٌ",
        ])))
        self.assertEqual([x["arabic"] for x in left], list(map(n, [
            "ضَارٍ", "ضَاعَ", "ضَاقَ", "ضَالِعٌ", "ضَامَ", "ضَاهَى",
        ])))
        self.assertTrue(right[0]["examples_ar"][1].endswith(n("وَمِنَ الْمَعْزِ اثْنَيْنِ")))
        self.assertEqual(right[2]["example_evidence"][1], "printed_quran_excerpt_related_noun")
        self.assertEqual(right[3]["source_provenance"]["cross_reference"], n("ضَاقَ"))
        officer = stable("entries.json", "l1u13_008")
        self.assertEqual(officer["source_provenance"]["printed_plurals"], list(map(n, ["ضَوَابِطُ", "ضُبَّاطٌ"])))
        self.assertIn(n("يَضِيعُ"), left[1]["grammar"][0])
        self.assertIn(n("يَضُوعُ"), left[1]["grammar"][1])
        self.assertIn(n("عَلَيْكُمُ"), left[2]["examples_ar"][1])
        trouble = stable("entries_bayna_textbook_v2u11_20261210.json", "bayna_textbook_v2u11_042")
        self.assertEqual(trouble["source_provenance"]["example_continuation_pdf_page"], 212)
