import json
import unicodedata
import unittest
from pathlib import Path


class Print209LeftTest(unittest.TestCase):
    def test_scoped_headwords_and_vocalic_distinctions(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print209_left_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "ضِعْفٌ", "ضَغَائِنُ", "ضَغِينَةٌ", "ضَفَا", "ضَفَائِرُ", "ضَفَادِعُ",
        ])))
        self.assertEqual(rows[1]["source_provenance"]["cross_reference"], n("ضَغِينَةٌ"))
        self.assertEqual(rows[-1]["source_provenance"]["cross_reference"], n("ضِفْدَعٌ"))
        self.assertEqual(rows[0]["examples_ar"][0], n("قَالَ لِكُلٍّ ضِعْفٌ وَلَكِنْ لَا تَعْلَمُونَ"))
        weak = stable("entries_bayna_textbook_v2u03_20261210.json", "bayna_textbook_v2u03_036")
        self.assertEqual(weak["source_provenance"]["printed_headword"], n("ضَعْفٌ"))
        self.assertEqual(weak["source_provenance"]["cross_reference"], n("ضَعُفَ"))
        pressure = stable("entries.json", "l1u15_014")
        verb = stable("entries.json", "l1u15_035")
        self.assertEqual(pressure["source_provenance"]["cross_reference"], n("ضَغَطَ"))
        self.assertNotEqual(pressure["arabic"], verb["arabic"])
        self.assertIn(n("الْفِعْلِ"), verb["usage_note_ar"])
        for f, ident in [("entries_level3_03_04.json", "l3u04_009"),
                         ("entries_adjectives_material_20261025.json", "ind_adjective_material_20261025_018")]:
            self.assertEqual(stable(f, ident)["example_evidence"][:2],
                             ["printed_hadith_variant_distinguished_from_primary", "printed_quran_excerpt"])
