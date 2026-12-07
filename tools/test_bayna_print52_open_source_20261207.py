import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"

class Print52Open(unittest.TestCase):
    def test_source_and_original_id(self):
        def read(f):
            return {e["id"]:e for e in json.loads((D/f).read_text())["entries"]}
        rows=read("entries_bayna_print52_20261207.json")
        rows.update(read("entries_level2_11_12.json"))
        for i,n in [("l2u12_029",3),("001",2),("002",2),("003",2)]:
            e=rows[i if i.startswith("l2") else f"bayna_print52_20261207_{i}"]
            p=e["source_provenance"]
            self.assertEqual((p["printed_page"],p["pdf_page"]),(52,56))
            self.assertEqual(e["example_evidence"].count("printed_source_example"),n)
        first=rows["l2u12_029"]
        self.assertEqual(first["book_reference"]["index"],29)
        self.assertIn(unicodedata.normalize("NFC","تَعَلَّمَ الشَّابُّ أَنْ يَعْتَمِدَ عَلَى نَفْسِهِ."),first["examples_ar"])
