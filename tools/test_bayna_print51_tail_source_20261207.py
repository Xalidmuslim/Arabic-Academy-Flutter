import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"

class Print51Tail(unittest.TestCase):
    def test_printed_headers_and_editorial_separation(self):
        def rows(p):
            return {e["id"]:e for e in json.loads((D / p).read_text())["entries"]}
        data=rows("entries_bayna_print51_20261207.json")
        data.update(rows("entries_verbs_social_20261025.json"))
        for key,n in [('008',2),('009',2),('010',0),('editorial_verbs_social_20261025_055',1),('011',1)]:
            e=data[key if len(key)>3 else f"bayna_print51_20261207_{key}"]
            self.assertEqual(e["example_evidence"].count("printed_source_example"),n)
            self.assertEqual(e["source_provenance"]["printed_page"],51)
            self.assertTrue(e["grammar"] and e["antonyms"] and e["synonyms"])
        e=data["bayna_print51_20261207_008"]
        self.assertEqual(e["examples_ar"][1], unicodedata.normalize("NFC",
                         "﴿إِنْ نَقُولُ إِلَّا اعْتَرَاكَ بَعْضُ آلِهَتِنَا بِسُوءٍ﴾"))
