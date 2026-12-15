import json
import unicodedata
import unittest
from pathlib import Path


class Print200RightTest(unittest.TestCase):
    def test_existing_homographs_and_passive_quotation(self):
        data = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        f = "entries_bayna_print200_right_top_20261215.json"
        files = json.loads((data / "corpus_manifest.json").read_text())["files"]
        self.assertTrue(f"assets/data/{f}" in files)
        primacy, sing = json.loads((data / f).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in (primacy, sing)], list(map(n, ["صَدَارَةٌ", "صَدَحَ"])))
        self.assertIn(n("بِمَ اسْتَدْلَلْتَ"), primacy["usage_note_ar"])
        self.assertIn(n("صُدَاحًا"), sing["grammar"][0])

        def row(file, ident):
            return next(e for e in json.loads((data / file).read_text())["entries"] if e["id"] == ident)

        chest = row("entries.json", "l1u15_011")
        issued = row("entries_bayna_textbook_v4u07_20261211.json", "bayna_textbook_v4u07_017")
        export = row("entries_level2_09_10.json", "l2u09_025")
        self.assertEqual(chest["arabic"], n("صَدْرٌ"))
        self.assertEqual(issued["arabic"], n("صَدَرَ"))
        self.assertEqual(issued["examples_ar"][2], n("يَوْمَئِذٍ يَصْدُرُ النَّاسُ أَشْتَاتًا لِيُرَوْا أَعْمَالَهُمْ"))
        self.assertEqual(export["arabic"], n("صَدَّرَ"))
        self.assertEqual(export["source_provenance"]["example_continuation_print_column"], "left")
