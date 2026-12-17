import json
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/"assets/data"

def rows(file):
    return json.loads((D/file).read_bytes())["entries"]

class Print376LeftTop(unittest.TestCase):
    def test_evidence_and_open_masdar_differ(self):
        a,b,c,d=rows("entries_bayna_print376_left_top_20261217.json")
        for r in (a,b,c,d):
            for k in ("source_provenance", "visual_verification"):
                self.assertEqual(tuple(r[k][x] for x in ("printed_page","pdf_page","print_column","print_segment")), (376,379,"left","left_top"))
        self.assertEqual([x["arabic"] for x in (a,b,c,d)],["وَدَّ","وَدَائِعُ","وَدَجٌ","وَدَعَ"])
        self.assertEqual(a["source_provenance"]["quran_reference"],"4:102")
        self.assertEqual(b["source_provenance"]["printed_cross_reference"],"وَدِيعَةٌ")
        self.assertIn("printed_hadith_with_wording_variant", c["example_evidence"])
        self.assertEqual(d["source_provenance"]["printed_masdar_needs_reconciliation"],"دَعَةٌ")
        self.assertEqual(d["source_provenance"]["attested_masdar_leave"],"وَدْعٌ")
        self.assertIn("discrepancy_open",d["visual_verification"]["status"])
        e=next(x for x in rows("entries.json") if x["id"]=="l1u14_024")
        self.assertEqual(e["source_provenance"]["quran_reference"],"93:3")
        self.assertEqual(e["source_provenance"]["printed_masdar"],"وَدَاعٌ")
