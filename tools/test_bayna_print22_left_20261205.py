import json
from collections import Counter
import re
import unicodedata as ud
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "assets/data"
def load(name):
    return json.loads((P / name).read_text(encoding="utf-8"))["entries"]

class BayanPrint22Left(unittest.TestCase):
    def test_selected_corrections_and_stable_source(self):
        raw = {x["id"]: x for x in load("entries_bayna_scan_verified_20261112.json")}
        mirror = {x["arabic"]: x for x in load("reviewed_articles_v1.json")}
        manifest = json.loads((P / "corpus_manifest.json").read_text())["files"]
        raw.update({e["id"]: e for e in load("entries_bayna_print22_restored_20261205.json")})
        names = Counter(re.sub(r"[\u064b-\u065f]", "", ud.normalize("NFC", e["arabic"])) for f in manifest for e in load(Path(f).name))
        self.assertEqual(names["أعنز"], 1)
        for n, word, field, fragment in [
            (463, 'أَعْمَامٌ', 'usage_note_ar', 'أَخُو الْأُمِّ'),
            (464, 'أَعْمَشُ', 'grammar', 'عُمْشٌ'),
            (465, 'أَعْمَقُ', 'examples_ar', 'هَذِهِ الْبِئْرُ'),
            (466, 'أَعْمَى', 'grammar', 'عُمْيٌ'),
            (467, 'أَعِنَّةٌ', 'grammar', 'ع ن ن'),
            (468, 'أَعْوَامٌ', 'grammar', 'ع و م'),
            (469, 'أَعْوَرُ', 'grammar', 'عُورٌ'),
            (470, 'أَعْيَادٌ', 'grammar', 'ع و د'),
            (471, 'أَعْيُنٌ', 'grammar', 'أَفْعُلٍ'),
            (472, 'أَغَاثَ', 'grammar', 'أَغِثْ'),
            (473, 'أَغَارَ', 'grammar', 'أَغِرْ'),
            ('restored', 'أَعْنُزٌ', 'grammar', 'عَنْزٌ'),
        ]:
            with self.subTest(word=word):
                x = raw[f"bayna_scan_v1_{n}" if isinstance(n,int) else "bayna_print22_restored_20261205_001"]
                y = mirror[word]
                self.assertEqual(x["arabic"],word)
                self.assertEqual((x["source_provenance"]["pdf_page"],x["source_provenance"]["printed_page"]),(26,22))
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
