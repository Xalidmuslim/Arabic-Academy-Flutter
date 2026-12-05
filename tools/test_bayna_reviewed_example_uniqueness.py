import json
from pathlib import Path
import unittest

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"


class BayanScanExampleUniqueness(unittest.TestCase):
    def test_examples_are_not_duplicated_when_amending_a_source_article(self):
        def read(name):
            return json.loads((DATA / (name + ".json")).read_text())["entries"]

        source = read("entries_bayna_scan_verified_20261112") + read("entries_bayna_print15_19_restored_20261121")
        mirror = {row["arabic"]: row for row in read("reviewed_articles_v1")}
        for row in source:
            with self.subTest(id=row["id"]):
                examples = row["examples_ar"]
                self.assertEqual(len(examples), len(set(examples)))
                if row["arabic"] in mirror:
                    overlay_text = [e["ar"] for e in mirror[row["arabic"]]["examples"]]
                    self.assertEqual(len(overlay_text), len(set(overlay_text)))
