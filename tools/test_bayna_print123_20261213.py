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
            if row.get("source_provenance", {}).get("printed_page") == 123:
                yield row

class Print123AuditTest(unittest.TestCase):
    def test_exact_printed_heads_and_page(self):
        actual = list(rows())
        heads = "حُلْمٌ حُلُمٌ حِلْمٌ حَلُوَ حَلْوَى حَلْوِيَّاتٌ حُلِيٌّ حَلِيبٌ حِلْيَةٌ حَلِيفٌ حَلِيمٌ حُمَّ حَمَاةٌ حِمَارٌ حَمَاسٌ حَمَّامٌ حَمَامٌ حَمَامَةٌ"
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in actual},set(map(N,heads.split())))
        for e in actual:
            self.assertEqual(e["source_provenance"]["pdf_page"],127)
            self.assertEqual(len(e["examples_ar"]),len(e["example_evidence"]))

    def test_near_homographs_and_their_sources(self):
        a = {e["source_provenance"]["printed_headword"]:e for e in rows()}
        self.assertEqual(a[N("حُلْمٌ")]["source_provenance"]["quran_reference"],"12:44")
        self.assertEqual(a[N("حُلُمٌ")]["source_provenance"]["quran_reference"],"24:59")
        self.assertEqual(a[N("حِلْمٌ")]["source_provenance"]["quran_reference"],"52:32")
        self.assertIn(N("حَلُوَ"),a[N("حَلُوَ")]["grammar"][0])
        self.assertIn(N("حَلَا"),a[N("حَلُوَ")]["grammar"][0])
        self.assertEqual(a[N("حَمَّامٌ")]["id"],"l1u2_026")
        self.assertNotEqual(a[N("حَمَّامٌ")]["id"],a[N("حَمَامٌ")]["id"])

    def test_carryover_is_attributed_to_the_entry_where_it_begins(self):
        a = {e["source_provenance"]["printed_headword"]:e for e in rows()}
        e = a[N("حَمَامَةٌ")]
        self.assertEqual((e["source_provenance"]["continuation_printed_page"],e["source_provenance"]["continuation_pdf_page"]),(124,128))
        self.assertIn(N("عِشْرِينَ حَمَامَةً")," ".join(e["examples_ar"]))
        self.assertEqual(a[N("حِلْيَةٌ")]["source_provenance"]["quran_reference"],"16:14; 43:18")
