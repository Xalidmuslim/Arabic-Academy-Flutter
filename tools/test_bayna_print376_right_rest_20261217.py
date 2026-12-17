import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"

def rows(file):
    return json.loads((D/file).read_bytes())["entries"]

class Print376RightRest(unittest.TestCase):
    def test_distinct_headwords_and_two_column_tail(self):
        a,b,c,d=rows("entries_bayna_print376_right_rest_20261217.json")
        for r in (a,b,c,d):
            for k in ("source_provenance", "visual_verification"):
                self.assertEqual(tuple(r[k][x] for x in ("printed_page","pdf_page","print_column","print_segment")), (376,379,"right","right_rest"))
        self.assertEqual([x["arabic"] for x in (a,b,c,d)],["وَجِيهٌ","وَحْشٌ","وُحُوشٌ","وَخْزٌ"])
        self.assertEqual(a["source_provenance"]["quran_reference"],"3:45")
        self.assertEqual(c["source_provenance"]["printed_cross_reference"],b["arabic"])
        self.assertEqual(d["source_provenance"]["printed_columns_span"],["right","left"])
        self.assertIn("لَا يَشْعُرُ بِوَخْزِ الْإِبَرِ",d["examples_ar"][1])

    def test_only_printed_sense_attributed_to_print(self):
        a=next(x for x in rows("entries.json") if x["id"]=="level1_topic1_010")
        self.assertEqual(a["source_provenance"]["printed_scope"],"isolation_only")
        self.assertIn("دُرُوسًا",a["meaning_ar"])
        b=next(x for x in rows("entries_bayna_textbook_v3u16_20261208.json") if x["id"]=="bayna_textbook_v3u16_061")
        self.assertEqual(b["source_provenance"]["quran_reference"],"74:11")
        self.assertTrue(any("الْعَائِدِ الْمَحْذُوفِ" in str(b[k]) for k in ("usage_note_ar","grammar")))
