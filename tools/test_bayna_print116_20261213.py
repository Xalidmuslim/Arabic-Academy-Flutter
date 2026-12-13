import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print116_20261213.json"

class Printed116Test(unittest.TestCase):
    def test_motion_and_vocalization_are_both_recorded(self):
        motion = get(PAGE, "bayna_print116_20261213_004")
        self.assertEqual(N(motion["arabic"]), N("حَرَّكَ"))
        self.assertIn(N("حَرْفٍ"), " ".join(motion["additional_meanings_ar"]))
        self.assertEqual((motion["source_provenance"]["printed_page"],motion["source_provenance"]["pdf_page"]),(116,120))

    def test_evidence_does_not_conflate_prohibition_and_state(self):
        transitive = get("entries_bayna_textbook_v3u07_20261210.json", "bayna_textbook_v3u07_019")
        stative = get("entries_bayna_textbook_v3u04_20261210.json", "bayna_textbook_v3u04_018")
        self.assertEqual(N(transitive["arabic"]), N("حَرَّمَ"))
        self.assertEqual(N(stative["arabic"]), N("حَرُمَ"))
        self.assertIn(N("حُرِّمَتْ"), stative["usage_note_ar"])
        self.assertEqual(stative["source_provenance"]["quran_reference"],"4:23")

    def test_party_continues_on_117(self):
        row = get(PAGE, "bayna_print116_20261213_017")
        p = row["source_provenance"]
        self.assertEqual(N(row["arabic"]),N("حِزْبٌ"))
        self.assertEqual((p["printed_page"],p["pdf_page"],p["continuation_printed_page"],p["continuation_pdf_page"]),(116,120,117,121))
        self.assertEqual(p["quran_reference"],"58:22")
