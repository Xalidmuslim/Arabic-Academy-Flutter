import json
import unittest
import unicodedata as U
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def n(s):
    return U.normalize("NFC", s)

def all_rows():
    m = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text())
    for name in next(v for v in m.values() if isinstance(v, list)):
        yield from json.loads((ROOT / name).read_text())["entries"]

def rows():
    return [e for e in all_rows() if e.get("source_provenance", {}).get("printed_page") == 125]

class Print125AuditTest(unittest.TestCase):
    def test_exact_printed_heads_and_page(self):
        heads = "حَنْجَرَةٌ حَنِيَّةٌ الْحَنِيفِيَّةُ حَوَادِثُ حِوَارٌ حَوَاسِيبُ حَوَافِزُ حَوَالَيْ حَوْضٌ حَوْقَلَ حَوْلٌ حَوَّلَ حَوَى حَيٌّ حَيَاءٌ حَيَاةٌ حِيَاضٌ حَيَّةٌ حَيْثُ حَيَّرَ حَيْرَةٌ حَيْضٌ حَيْفٌ حِيلَةٌ"
        a = rows()
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in a},set(map(n,heads.split())))
        for e in a:
            self.assertEqual(e["source_provenance"]["pdf_page"],129)
            self.assertEqual(len(e["examples_ar"]),len(e["example_evidence"]))

    def test_existing_homographs_remain_usable(self):
        a = {e["id"]:e for e in rows()}
        for key in ("l1u3_001","ind_noun_community_20261026_016"):
            self.assertIn(n("مَدِينَة"),a[key]["meaning_ar"])
            self.assertIn(n("حَيَاةٌ")," ".join(a[key]["additional_meanings_ar"]))
            self.assertIn("adjectival_sense_only",a[key]["source_provenance"]["evidence_scope"])
        e=a["bayna_textbook_v3u14_036"]
        self.assertIn(n("صِفَةٌ"),e["meaning_ar"])
        self.assertIn(n("الزَّوَاحِفِ")," ".join(e["additional_meanings_ar"]))
        adverb=next(e for e in all_rows() if e["id"]=="bayna_textbook_v1u14_016")
        self.assertEqual(adverb["arabic"],n("حَوْلَ"))
        self.assertNotEqual(adverb.get("source_provenance",{}).get("printed_page"),125)

    def test_disputed_form_and_repeated_verse_not_silently_regularized(self):
        a = {e["source_provenance"]["printed_headword"]:e for e in rows()}
        self.assertEqual(a[n("حَوَى")]["source_provenance"]["printed_masdar_as_read"],n("حِوَايَةً"))
        self.assertIn(n("حَوَايَةٌ"),a[n("حَوَى")]["grammar"][0])
        self.assertEqual(a[n("حَيْثُ")]["source_provenance"]["quran_reference"],"2:144; 2:150")
        self.assertEqual(a[n("حَنِيَّةٌ")]["source_provenance"]["printed_headword"],n("حَنِيَّةٌ"))
