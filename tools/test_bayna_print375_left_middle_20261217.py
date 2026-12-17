import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"
F = "entries_bayna_print375_left_middle_20261217.json"
def rows(f):
    return json.loads((D/f).read_bytes())["entries"]

class Print375LeftMiddleTest(unittest.TestCase):
    def test_base_verb_and_cited_derivative_are_distinguished(self):
        m = json.loads((D/"corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/"+F),1)
        a,*rest=rows(F)
        self.assertEqual([x["arabic"] for x in rest],["وَجَعٌ","وَجَفَ","وَجِلَ","وَجْنَةٌ"])
        self.assertEqual([x["source_provenance"].get("quran_reference") for x in rest],[None,"79:8","8:2",None])
        self.assertEqual(a["arabic"],"وَجَسَ")
        self.assertEqual(a["source_provenance"]["printed_quran_derivative"],"أَوْجَسَ")
        self.assertEqual(a["source_provenance"]["quran_reference"],"11:70")
        b=next(x for x in rows("entries_bayna_textbook_v2u01_20261209.json") if x["id"]=="bayna_textbook_v2u01_068")
        self.assertEqual(b["source_provenance"]["quran_reference"],"38:44")
        self.assertEqual(b["book_reference"]["printed_lesson_page"],15)
        self.assertEqual(len(b["examples_ar"]),4)

    def test_edited_prose_is_normalized_and_arabic_only(self):
        import re
        import unicodedata
        updated = next(x for x in rows("entries_bayna_textbook_v2u01_20261209.json") if x["id"]=="bayna_textbook_v2u01_068")
        for row in [updated, *rows(F)]:
            for key in ("meaning_ar", "grammar", "usage_note_ar", "examples_ar", "synonyms", "antonyms", "collocations", "additional_meanings_ar"):
                val = row[key]
                s = " ".join(val) if isinstance(val, list) else val
                self.assertTrue(unicodedata.is_normalized("NFC", s), (row["id"], key))
                self.assertIsNone(re.search(r"[А-Яа-яЁё]", s), (row["id"], key))
