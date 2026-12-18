import json
import unittest
from pathlib import Path
from unicodedata import normalize


class PrintedAnatomyLabelsTest(unittest.TestCase):
    def test_labels_are_not_misattributed_as_printed_headwords(self):
        root = Path(__file__).resolve().parents[1]
        assets = root / "assets/data"
        files = json.loads((assets / "corpus_manifest.json").read_text())["files"]
        for page, label, title in ((20, "سرة", "سُرَّةٌ"), (21, "زائدة", "زَائِدَةٌ دُودِيَّةٌ")):
            file = f"entries_bayna_print{page}_anatomy_label_20261218.json"
            self.assertIn("assets/data/" + file, files)
            data = json.loads((assets / file).read_text())
            row, = data["entries"]
            self.assertEqual(row["arabic"], normalize("NFC", title))
            proof = row["source_provenance"]
            self.assertEqual((proof["printed_page"], proof["pdf_page"]), (page, page + 4))
            self.assertEqual(proof["printed_illustration_label"], label)
            self.assertNotIn("printed_headword", proof)
            self.assertEqual(row["book_references"], [])
            self.assertEqual(row["example_evidence"], ["editorial_example_i3rab_reviewed"])
