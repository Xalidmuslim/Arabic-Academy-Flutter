import json
import unicodedata
import unittest
from pathlib import Path


class Print208RightTest(unittest.TestCase):
    def test_scoped_senses_and_distinct_headwords(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print208_right_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "ضَبٌّ", "ضَجَّ", "ضَجَّةٌ", "ضَجِرَ", "ضَجِيجٌ",
        ])))
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], n("ضَجَّ"))
        self.assertEqual(rows[4]["source_provenance"]["cross_reference"], n("ضَجَّ"))
        fog = stable("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_012")
        self.assertIn("https://www.weather.gov/otx/full_weather_glossary", fog["sources"])
        control = stable("entries_level3_03_04.json", "l3u04_013")
        self.assertEqual(control["source_provenance"]["cross_reference"], n("ضَبَطَ"))
        laugh = stable("entries_level3_07_08.json", "l3u08_028")
        self.assertEqual(laugh["examples_ar"][1], n("وَأَنَّهُ هُوَ أَضْحَكَ وَأَبْكَى"))
        self.assertEqual(laugh["examples_ar"][2], n("وَكُنْتُمْ مِنْهُمْ تَضْحَكُونَ"))
        self.assertEqual(laugh["example_evidence"][1:3], ["printed_quran_full_verse_related_verb", "printed_quran_excerpt"])
