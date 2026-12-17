import json
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/"assets/data"
def rows(file):
    return json.loads((D/file).read_bytes())["entries"]

class Print376LeftTail(unittest.TestCase):
    def test_unattributed_verse_and_disputed_conjugation(self):
        rain,fat,deposit,leave,inherit=rows("entries_bayna_print376_left_tail_20261217.json")
        for r in (rain,fat,deposit,leave,inherit):
            for k in ("source_provenance", "visual_verification"):
                self.assertEqual(tuple(r[k][x] for x in ("printed_page","pdf_page","print_column","print_segment")), (376,379,"left","left_tail"))
        self.assertEqual(rain["source_provenance"]["quran_references"],["24:43","30:48"])
        self.assertEqual(rain["source_provenance"]["printed_gloss"],"مَطَرٌ شَدِيدٌ")
        self.assertEqual(leave["source_provenance"]["printed_present"],"يَذِرُ")
        self.assertEqual(leave["source_provenance"]["independent_present_leave"],"يَذَرُ")
        self.assertIn("discrepancy_open",leave["visual_verification"]["status"])
        self.assertEqual(inherit["source_provenance"]["printed_masdar"],"وَرْثٌ")
        self.assertIn("printed_supplication_parallel_attested", deposit["example_evidence"])
        x=next(i for i in rows("entries_bayna_textbook_v4u03_20261211.json") if i["id"]=="bayna_textbook_v4u03_067")
        self.assertEqual(x["source_provenance"]["quran_reference"],"85:14")
