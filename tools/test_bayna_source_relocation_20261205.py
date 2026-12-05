import json
import re
import unicodedata as ud
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def rows(name):
    return json.loads((ROOT / "assets/data" / name).read_text(encoding="utf-8"))["entries"]

class BayanSourceRelocation(unittest.TestCase):
    def test_exact_printed_plurals_have_distinct_ids_and_location(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text())["files"]
        raw = [e for f in manifest for e in json.loads((ROOT/f).read_text())["entries"]]
        mirror = {e["arabic"]: e for e in rows("reviewed_articles_v1.json")}
        for word, page, id_, one in [
            ("أَطْقُمٌ",22,"bayna_print15_19_restored_20261121_002","طَقْمٌ"),
            ("أَعْذَاقٌ",23,"bayna_print15_19_restored_20261121_003","عِذْقٌ"),
            ("أَعْنَاقٌ",26,"bayna_scan_v1_435","عُنُقٍ"),
        ]:
            with self.subTest(word=word):
                found = [e for e in raw if ud.normalize("NFC",e["arabic"]) == word]
                self.assertEqual(len(found),1)
                e = found[0]
                self.assertEqual(e["id"],id_)
                self.assertEqual(e["source_provenance"]["pdf_page"],page)
                self.assertEqual(e["source_provenance"]["printed_page"],page-4)
                y = mirror[word]
                self.assertEqual((y["source_pdf_page"],y["source_printed_page"]),(page,page-4))
                self.assertEqual(e["visual_verification"],y["visual_verification"])
                self.assertIn(one," ".join(e["grammar"]))
                for value in [e["meaning_ar"],*e["grammar"],*e["examples_ar"],e["usage_note_ar"]]:
                    self.assertEqual(value,ud.normalize("NFC",value))
                    self.assertIsNone(re.search(r"[А-Яа-яЁё]",value))
        past = next(e for e in raw if e["id"]=="bayna_scan_v1_435")
        self.assertEqual(past["source_provenance"]["misattribution_history"]["printed_headword"],"أَعْذَاقٌ")
        self.assertEqual(past["source_provenance"]["misattribution_history"]["pdf_page"],23)

if __name__ == "__main__":
    unittest.main()
