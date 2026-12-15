import json
import unicodedata
import unittest
from pathlib import Path


class Print201RightTest(unittest.TestCase):
    def test_evidence_and_meaning_specific_vowels(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print201_right_top_20261215.json"
        def obj(file):
            return json.loads((d / file).read_text())
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "صُدُورٌ", "صَدًى", "صَدِيَ", "صَدِيدٌ", "صَرَّ", "صَرَاصِيرُ",
            "صِرَاطٌ", "صُرَّةٌ", "صَرْحٌ",
        ])))
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"], n("صَدْرٌ"))
        self.assertIn(n("يَصْدَى"), rows[2]["grammar"][0])
        self.assertIn(n("يَصُرُّ"), rows[4]["grammar"][0])
        self.assertIn(n("يَصِرُّ"), rows[4]["grammar"][0])
        self.assertEqual(rows[3]["examples_ar"][1], n("مِنْ وَرَائِهِ جَهَنَّمُ وَيُسْقَى مِنْ مَاءٍ صَدِيدٍ"))
        self.assertEqual(rows[6]["source_provenance"]["quran_reference"], "1:6")
        self.assertEqual(rows[-1]["example_evidence"][1], "printed_quran_excerpt")
        self.assertTrue(rows[-1]["examples_ar"][1].endswith(n("إِلَهِ مُوسَى")))
        friend = next(e for e in obj("entries.json")["entries"] if e["id"] == "demo11")
        self.assertEqual(friend["examples_ar"][1], n("وَلَا صَدِيقٍ حَمِيمٍ"))
        self.assertEqual(friend["book_references"][0]["printed_glossary_position"], 18)
