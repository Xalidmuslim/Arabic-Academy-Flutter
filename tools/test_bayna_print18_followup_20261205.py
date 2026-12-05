import json
import re
import unicodedata as ud
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "assets/data"
def load(name):
    return json.loads((P / name).read_text(encoding="utf-8"))["entries"]

class BayanPrint18Followup(unittest.TestCase):
    def test_selected_corrections_and_stable_source(self):
        raw = {x["id"]: x for x in load("entries_bayna_scan_verified_20261112.json")}
        mirror = {x["arabic"]: x for x in load("reviewed_articles_v1.json")}
        for n, word, field, fragment in [
            (398,"أَطْعَمَ","grammar","ثُلَاثِيٌّ مَزِيدٌ"),
            (399,"أَطْعِمَةٌ","usage_note_ar","طَعَامٌ طَيِّبٌ"),
            (401,"أَطْفَالٌ","meaning_ar","مِنَ الْبَنِينَ وَالْبَنَاتِ"),
            (402,"أَطَلَّ","additional_meanings_ar","إِطْلَالِ الْبَيْتِ عَلَى الْبَحْرِ"),
        ]:
            with self.subTest(word=word):
                x = raw[f"bayna_scan_v1_{n}"]
                y = mirror[word]
                self.assertEqual(x["arabic"],word)
                self.assertEqual((x["source_provenance"]["pdf_page"],x["source_provenance"]["printed_page"]),(22,18))
                val = x[field]
                self.assertIn(ud.normalize("NFC",fragment), " ".join(val) if isinstance(val,list) else val)
                self.assertEqual([x["meaning_ar"],*x["additional_meanings_ar"]],[v["ar"] for v in y["definition"]])
                self.assertEqual(x["grammar"],[v["ar"] for v in y["grammar"]])
                self.assertEqual(x["examples_ar"],[v["ar"] for v in y["examples"]])
                self.assertEqual(x["usage_note_ar"],y["important"][0]["ar"])
                parts=[x["meaning_ar"],*x["additional_meanings_ar"],*x["grammar"],*x["examples_ar"],x["usage_note_ar"]]
                self.assertTrue(all(v==ud.normalize("NFC",v) for v in parts))
                self.assertFalse(any(re.search(r"[А-Яа-яЁё]",v) for v in parts))

if __name__=="__main__":
    unittest.main()
