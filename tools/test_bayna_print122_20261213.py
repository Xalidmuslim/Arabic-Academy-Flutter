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
            if row.get("source_provenance", {}).get("printed_page") == 122:
                yield row

class Print122AuditTest(unittest.TestCase):
    def test_exact_printed_heads_and_page(self):
        actual = list(rows())
        heads = "حُكُومَةٌ حَكِيمٌ حَلَّ حَلَّاقٌ حَلَاقِيمُ حَلَالٌ حَلَاوَةٌ حَلَبَ حِلْسٌ حَلَفَ حُلَفَاءُ حَلَقَ حَلْقَةٌ حُلْقُومٌ حَلَّلَ حَلُمَ حَلَمَ"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in actual},set(map(N,heads.split())))
        for e in actual:
            self.assertEqual(e["source_provenance"]["pdf_page"],126)

    def test_halama_and_haluma_remain_distinct(self):
        a = {e["source_provenance"]["printed_headword"]:e for e in rows()}
        self.assertEqual(a[N("حَلَمَ")]["id"],"editorial_verbs_home_20261025_018")
        self.assertNotEqual(a[N("حَلَمَ")]["id"],a[N("حَلُمَ")]["id"])
        self.assertIn(N("حِلْمًا"),a[N("حَلُمَ")]["grammar"][0])
        self.assertIn(N("حُلْمٌ"),a[N("حَلَمَ")]["grammar"][0])

    def test_references_and_halq_separation(self):
        a = {e["source_provenance"]["printed_headword"]:e for e in rows()}
        self.assertEqual(a[N("حَكِيمٌ")]["source_provenance"]["quran_reference"],"9:28")
        self.assertEqual(a[N("حَلَالٌ")]["source_provenance"]["quran_reference"],"5:88")
        self.assertEqual(a[N("حَلَاقِيمُ")]["source_provenance"]["cross_reference"],N("حُلْقُومٌ"))
        self.assertEqual(a[N("حَلَقَ")]["id"],"bayna_textbook_v1u14_015")
