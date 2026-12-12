import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

class PrintedPage71Test(unittest.TestCase):
    def test_right_opening_preserves_the_excerpt_bounds_and_existing_ids(self):
        new = json.loads((D / "entries_bayna_print71_20261212.json").read_text())["entries"][:4]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بَغْتَةً","بُغْضٌ","بَغْضَاءُ","بَغْلٌ")])
        self.assertTrue(new[0]["examples_ar"][1].endswith(N("وَهُمْ لَا يَشْعُرُونَ.")))
        self.assertTrue(new[2]["examples_ar"][0].endswith(N("وَالْبَغْضَاءَ.")))
        self.assertTrue(new[3]["examples_ar"][0].endswith(N("مَا لَا تَعْلَمُونَ.")))
        for f,i,ref in (
            ("entries_bayna_textbook_v3u12_20261210.json","bayna_textbook_v3u12_015","بَقِيَ"),
            ("entries_bayna_textbook_v4u04_20261211.json","bayna_textbook_v4u04_013","بُقْعَة"),
        ):
            e=next(e for e in json.loads((D / f).read_text())["entries"] if e["id"]==i)
            self.assertEqual(e["source_provenance"]["pdf_page"],75)
            self.assertEqual(e["source_provenance"]["cross_reference"],N(ref))
            self.assertTrue(all(x=="editorial_example_i3rab_reviewed" for x in e["example_evidence"]))

    def test_right_closing_separates_homographs_and_marks_cross_column_examples(self):
        new = json.loads((D / "entries_bayna_print71_20261212.json").read_text())["entries"][4:9]
        self.assertEqual([x["arabic"] for x in new], [N(x) for x in ("بِقَالَةٌ","بَقَايَا","بَقَرٌ","بَقَرَ","بَقَرَةٌ")])
        self.assertEqual(new[2]["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(new[4]["examples_ar"][0],N("إِنَّ اللَّهَ يَأْمُرُكُمْ أَنْ تَذْبَحُوا بَقَرَةً."))
        e=next(e for e in json.loads((D/"entries_level2_09_10.json").read_text())["entries"] if e["id"]=="l2u10_016")
        self.assertEqual(e["source_provenance"]["continued_in_printed_column"],"left")
        self.assertEqual(e["example_evidence"][:2],["printed_source_example"]*2)
