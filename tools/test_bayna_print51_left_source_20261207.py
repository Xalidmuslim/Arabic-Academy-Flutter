import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"

class Print51Left(unittest.TestCase):
    def test_preserves_duplicate_ids_and_source_metadata(self):
        def rows(file):
            return {x["id"]: x for x in json.loads((D / file).read_text())["entries"]}
        a=rows("entries_level3_11_12.json")
        s=rows("entries_verbs_social_20261025.json")["editorial_verbs_social_20261025_008"]
        b=rows("entries_verbs_learning_20261025.json")["editorial_verbs_learning_20261025_028"]
        c=rows("entries_bayna_print51_20261207.json")["bayna_print51_20261207_007"]
        self.assertEqual(s["merged_at_runtime_into_id"], "l3u12_029")
        self.assertEqual(s["meaning_ar"],a["l3u12_029"]["meaning_ar"])
        self.assertTrue(set(s["examples_ar"]).issubset(a["l3u12_029"]["examples_ar"]))
        for e,n in [(a["l3u12_012"],0),(a["l3u12_029"],2),(b,2),(c,2)]:
            source=e["source_provenance"]
            self.assertEqual((source["printed_page"],source["pdf_page"]),(51,55))
            self.assertEqual(e["example_evidence"].count("printed_source_example"),n)
            self.assertTrue(e["grammar"] and e["synonyms"] and e["antonyms"] and e["sources"])
        self.assertEqual(a["l3u12_029"]["book_reference"]["index"],29)
