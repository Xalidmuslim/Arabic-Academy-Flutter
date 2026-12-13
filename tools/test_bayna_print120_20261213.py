import json
import unittest
import unicodedata as U
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets" / "data"
N = lambda s: U.normalize("NFC", s)

def rows():
    m = json.loads((D / "corpus_manifest.json").read_text())
    for name in next(v for v in m.values() if isinstance(v, list)):
        corpus = D.parents[1] / name
        for row in json.loads(corpus.read_text())["entries"]:
            if row.get("source_provenance", {}).get("printed_page") == 120:
                yield row

class Print120AuditTest(unittest.TestCase):
    def test_exact_printed_heads_and_provenance(self):
        actual = list(rows())
        expected = set(map(N, "حَضْرَةٌ حِضْنٌ حَضَنَ حُضُورٌ حَطَّ حُطَامٌ حَطَبٌ حَطَّمَ حَظٌّ حَظَرَ حَظِيَ حَظِيرَةٌ حِفَاظٌ حَفَدَةٌ حَفَرَ حُفْرَةٌ حَفَزَ حِفْظٌ حَفِظَ حَفَلَ حَفْلَةٌ".split()))
        self.assertEqual({e["source_provenance"]["printed_headword"] for e in actual},expected)
        for e in actual:
            self.assertEqual(e["source_provenance"]["pdf_page"], 124)
            self.assertEqual(len(e["examples_ar"]), len(e["example_evidence"]))
            self.assertNotRegex(e["usage_note_ar"], "[А-Яа-яЁё]")

    def test_noun_verb_and_form_three_masdars_not_conflated(self):
        actual = list(rows())
        by_head = {e["source_provenance"]["printed_headword"]:e for e in actual}
        self.assertEqual(by_head[N("حِفَاظٌ")]["source_provenance"]["cross_reference"], N("حَافَظَ"))
        self.assertEqual(by_head[N("حِفْظٌ")]["source_provenance"]["cross_reference"], N("حَفِظَ"))
        self.assertNotEqual(by_head[N("حِفْظٌ")]["id"], by_head[N("حَفِظَ")]["id"])
        self.assertIn(N("الْحَاضِرُونَ"), by_head[N("حُضُورٌ")]["grammar"][0]+ " ".join(by_head[N("حُضُورٌ")]["additional_meanings_ar"]))

    def test_existing_ids_and_citation_boundaries(self):
        by_id = {e["id"]:e for e in rows()}
        self.assertEqual(by_id["bayna_textbook_v2u10_024"]["source_provenance"]["printed_headword"], N("حَطَّ"))
        self.assertEqual(by_id["l2u05_039"]["source_provenance"]["quran_reference"], "37:7")
        p = by_id["editorial_verbs_nature_20261025_086"]
        self.assertIn(N("إِسْنَادُ هَذَا اللَّفْظِ ضَعِيفٌ"), p["usage_note_ar"])
        self.assertIn("https://dorar.net/h/BzrSOm9n/osoul", p["sources"])
