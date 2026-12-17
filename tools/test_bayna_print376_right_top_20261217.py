import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"

def row(file, id):
    return next(x for x in json.loads((D/file).read_bytes())["entries"] if x["id"]==id)

class Print376RightTop(unittest.TestCase):
    def test_cross_page_face_and_distinct_plural_reference(self):
        x=row("entries_semantic_disambiguation_20261025.json","semantic_polysemy_20261025_004")
        s=x["source_provenance"]
        self.assertEqual(s["printed_pages_span"],[375,376])
        self.assertEqual(s["pdf_pages_span"],[378,379])
        self.assertEqual(s["printed_example_page"],376)
        self.assertEqual(s["quran_reference"],"75:22")
        self.assertEqual(x["examples_ar"][0],"وُجُوهٌ يَوْمَئِذٍ نَاضِرَةٌ")
        y=row("entries_bayna_textbook_v4u10_20261211.json","bayna_textbook_v4u10_043")
        self.assertEqual(y["source_provenance"]["printed_cross_reference"],"وَجْهٌ")
        self.assertNotIn("printed_quran_excerpt",y["example_evidence"])
    def test_letter_forms_and_distinct_senses(self):
        x=row("entries.json","l2u04_048")
        y=row("entries_level3_13_14.json","l3u13_030")
        for r in (x,y):
            self.assertEqual(r["source_provenance"]["printed_present"],"يُوَجِّهُ")
            self.assertEqual(len(r["additional_meanings_ar"]),2)
        self.assertNotEqual(x.get("book_references"),y.get("book_references"))
        p=D/"entries_bayna_print376_right_top_20261217.json"
        self.assertEqual([r["arabic"] for r in json.loads(p.read_bytes())["entries"]],["وُجُودٌ","وَجِيزٌ"])
