import json
import re
import unicodedata as ud
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "assets/data"
def load(name):
    return json.loads((P / name).read_text(encoding="utf-8"))["entries"]

class BayanPrint19Left(unittest.TestCase):
    def test_selected_corrections_and_stable_source(self):
        raw = {x["id"]: x for x in load("entries_bayna_scan_verified_20261112.json")}
        mirror = {x["arabic"]: x for x in load("reviewed_articles_v1.json")}
        for n, word, field, fragment in [
            (434,"أَعْذَارٌ","grammar","ع ذ ر"),
            (436,"أَعْرَابٌ","grammar","لَا وَاحِدَ لَهُ مِنْ لَفْظِهِ"),
            (437,"أَعْرَابِيٌّ","meaning_ar","مَنْسُوبٌ إِلَى الْأَعْرَابِ"),
            (438,"أَعْرَاسٌ","grammar","ع ر س"),
            (439,"أَعْرَاضٌ","usage_note_ar","مَدْخَلَيْنِ"),
            (440,"إِعْرَاضٌ","grammar","إِفْعَالٍ"),
            (441,"أَعْرَاقٌ","additional_meanings_ar","أَوْعِيَةٌ دَمَوِيَّةٌ"),
            (442,"أَعْرَبَ","additional_meanings_ar","عَلَامَةَ إِعْرَابِهَا"),
            (443,"أَعْرَسَ","grammar","عُرْسًا"),
            (444,"أَعْرَضَ","grammar","الْأَمْرُ: أَعْرِضْ"),
            (445,"أَعَزُّ","grammar","ع ز ز"),
            (446,"أَعْشَابٌ","grammar","ع ش ب"),
            (447,"أَعْشَاشٌ","grammar","ع ش ش"),
            (448,"أَعْصَابٌ","meaning_ar","حُزَمٌ مِنْ أَلْيَافٍ"),
            (449,"إِعْصَارٌ","usage_note_ar","بِأَعَاصِيرَ"),
            (450,"أَعْضَاءٌ","additional_meanings_ar","أَفْرَادٌ"),
        ]:
            with self.subTest(word=word):
                x = raw[f"bayna_scan_v1_{n}"]
                y = mirror[word]
                self.assertEqual(x["arabic"],word)
                self.assertEqual((x["source_provenance"]["pdf_page"],x["source_provenance"]["printed_page"]),(23,19))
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
