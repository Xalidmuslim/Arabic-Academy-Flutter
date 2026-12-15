import json
import unicodedata
import unittest
from pathlib import Path


class Print200LeftTest(unittest.TestCase):
    def test_distinct_lexemes_quotation_boundaries_and_continuation(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print200_left_top_20261215.json"
        def obj(file):
            return json.loads((d / file).read_text())
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "صَدَعَ", "صُدْغٌ", "صُدَفٌ", "صُدْفَةٌ", "صَدَّقَ", "صَدَمَ", "صَدْمَةٌ",
        ])))
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], n("صُدْفَةٌ"))
        self.assertEqual(rows[4]["source_provenance"]["quran_reference"], "39:33")
        self.assertIn(n("يَصْدِمُ"), rows[5]["grammar"][0])
        self.assertEqual(rows[6]["source_provenance"]["example_continuation_pdf_page"], 205)
        def row(file, ident):
            return next(e for e in obj(file)["entries"] if e["id"] == ident)
        true = row("entries.json", "l1u6_017")
        charity = row("entries_level2_11_12.json", "l2u11_017")
        truth = row("entries_level2_11_12.json", "l2u11_024")
        self.assertEqual(true["source_provenance"]["quran_reference"], "3:95")
        self.assertEqual(charity["examples_ar"][0], n("خُذْ مِنْ أَمْوَالِهِمْ صَدَقَةً"))
        self.assertEqual(truth["arabic"], n("صِدْقٌ"))
