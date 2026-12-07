"""Printed page 59 starts with four standalone headwords, not the running header."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print59Open(unittest.TestCase):
    def test_opening_entries_and_source(self):
        f="entries_bayna_print59_20261207.json"
        self.assertIn("assets/data/"+f,read("corpus_manifest.json")["files"])
        a=read(f)["entries"][:4]
        self.assertEqual([r["arabic"] for r in a],["اِنْتِهَازِيٌّ","اِنْتَهَجَ","اِنْتَهَرَ","اِنْتَهَزَ"])
        for row in a:
            p=row["source_provenance"]
            self.assertEqual((p["printed_page"],p["pdf_page"]),(59,63))
            self.assertEqual(row["example_evidence"].count("printed_source_example"),1)
        self.assertIn("اِغْتَنَمَ",a[-1]["synonyms"][0])
