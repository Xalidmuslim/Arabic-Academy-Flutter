import json
import unittest
import unicodedata as U
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = lambda s: U.normalize("NFC", s)

def rows():
    m = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text())
    for name in next(v for v in m.values() if isinstance(v, list)):
        for row in json.loads((ROOT / name).read_text())["entries"]:
            if row.get("source_provenance", {}).get("printed_page") == 121:
                yield row

class Print121AuditTest(unittest.TestCase):
    def test_exact_printed_heads_and_page(self):
        actual = list(rows())
        heads = "حَفِيٌّ حَفِيدٌ حَقٌّ حَقَّ حَقَائِبُ حَقَائِقُ حَقَارَةٌ حَقَدَ حِقْدٌ حَقُرَ حَقَّقَ حَقْلٌ حَقَنَ حَقْنٌ حُقْنَةٌ حَقُودٌ حَقِيبَةٌ حَقِيرٌ حَقِيقَةٌ حُكْمٌ حَكَمَ حَكَمٌ حُكَمَاءُ حِكْمَةٌ"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in actual},set(map(N,heads.split())))
        for e in actual:
            self.assertEqual(e["source_provenance"]["pdf_page"],125)
            self.assertEqual(len(e["examples_ar"]),len(e["example_evidence"]))

    def test_two_plurals_hafi_and_quran_sources(self):
        actual = {e["source_provenance"]["printed_headword"]:e for e in rows()}
        p = actual[N("حَفِيٌّ")]
        self.assertIn(N("أَحْفِيَاءُ"), p["grammar"][0])
        self.assertIn(N("حُفَوَاءُ"), p["grammar"][0])
        self.assertEqual(p["source_provenance"]["quran_reference"],"19:47")
        self.assertEqual(actual[N("حَكَمَ")]["source_provenance"]["quran_reference"],"40:48; 5:42")

    def test_existing_meanings_and_nominal_verb_distinctions(self):
        all_rows = list(rows())
        ids = {e["id"]:e for e in all_rows}
        self.assertEqual(ids["l2u03_021"]["source_provenance"]["printed_headword"],N("حَقٌّ"))
        self.assertEqual(ids["ind_noun_health_20261025_024"]["source_provenance"]["printed_headword"],N("حُقْنَةٌ"))
        by_head = {e["source_provenance"]["printed_headword"]:e for e in all_rows}
        self.assertEqual(by_head[N("حَقَارَةٌ")]["source_provenance"]["cross_reference"],N("حَقُرَ"))
        self.assertEqual(by_head[N("حَقْنٌ")]["source_provenance"]["cross_reference"],N("حَقَنَ"))
        self.assertNotEqual(by_head[N("حَكَمَ")]["id"],by_head[N("حَكَمٌ")]["id"])
