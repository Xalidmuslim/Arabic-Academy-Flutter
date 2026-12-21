#!/usr/bin/env python3
"""Original printed lexicon headword and source-sense audit, pp. 22–26.

Checks the per-word evidence recorded after direct visual inspection of the
user's 404-page PDF. Independently written example sentences and final i'raab
are still a separate proofreading task.
"""
import json
import unicodedata
import unittest
from pathlib import Path

DATA=Path(__file__).resolve().parents[1]/"assets/data"
SCAN="a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995"
STATUS="printed_lemma_visible_vowels_checked_pedagogical_endings_not_literal_source"
COUNTS={26:24,27:27,28:21,29:23,30:23}

def canon(s):
    return unicodedata.normalize("NFC",s)

class LastSourceBatchFromOriginal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows=json.loads((DATA/"entries_bayna_scan_verified_20261112.json").read_text(encoding="utf-8"))["entries"]
        cls.prefix=rows
        cls.batch=[e for e in rows if e["source_provenance"]["pdf_page"] in COUNTS]
        cls.byword={canon(e["arabic"]):e for e in cls.batch}
        cls.review={canon(e["arabic"]):e for e in json.loads(
            (DATA/"reviewed_articles_v1.json").read_text(encoding="utf-8"))["entries"]}

    def test_current_page_attributions_after_documented_revocation(self):
        self.assertEqual(len(self.prefix),571)
        self.assertEqual(len(self.batch),118)
        self.assertEqual(len(self.byword),118)
        for p,n in COUNTS.items():
            self.assertEqual(sum(e["source_provenance"]["pdf_page"]==p for e in self.batch),n)

    def test_pages_20_21_are_illustrated_not_missing_dictionary_source_records(self):
        self.assertFalse([e for e in self.prefix if e["source_provenance"]["pdf_page"] in (24,25)])

    def test_evidence_per_article_and_no_fake_claim_for_new_examples(self):
        for e in self.batch:
            with self.subTest(headword=e["arabic"]):
                provenance=e["visual_verification"]
                p=e["source_provenance"]["pdf_page"]
                self.assertEqual(provenance["scan_sha256"],SCAN)
                self.assertEqual(provenance["pdf_page"],p)
                self.assertEqual(provenance["printed_page"],p-4)
                archived = self.review[canon(e["arabic"])]["visual_verification"]
                self.assertEqual(archived["status"],STATUS)
                self.assertEqual(archived["examples_status"],
                                 "independently_authored_pending_separate_i3rab_review")
                if e["id"] == "bayna_scan_v1_505":
                    self.assertEqual(provenance["status"],
                                     "printed_headword_visually_verified_editorial_article_reviewed")
                    self.assertEqual(provenance["examples_status"],
                                     "textbook_academy_and_editorial_examples_i3rab_reviewed_no_printed_dictionary_examples")
                    self.assertEqual(provenance["evidence_scope"],"standalone_headword_and_cross_reference")
                    self.assertEqual(e["source_provenance"]["cross_reference"],"فَرْدٌ")
                    self.assertEqual(e["example_evidence"],[
                        "editorial_example_i3rab_reviewed",
                        "academy_dictionary_example_i3rab_reviewed",
                        "printed_textbook_example",
                    ])
                else:
                    self.assertEqual(provenance,archived)

    def test_homographs_not_collapsed(self):
        for a,b in [
            ("أَعْلَى","أَعْلَنَ"),

            ("إِقْلَاعٌ","أَقْلَعَ"),
            ("أَفْلَحَ","أَفْلَسَ"),
        ]:
            self.assertIn(canon(a),self.byword)
            self.assertIn(canon(b),self.byword)
            self.assertNotEqual(canon(a),canon(b))
        # ID 523 still exists; it must not be used for the printed comparative.
        detached = next(x for x in self.prefix if x["id"] == "bayna_scan_v1_523")
        self.assertEqual(detached["arabic"], "أَفْقَرَ")
        self.assertIn(canon("أَفْقَدَ"), self.byword)
        for id_, lemma in (("bayna_scan_v1_543", "أَقْدَرُ"), ("bayna_scan_v1_548", "أَقْرَانٌ"), ("bayna_scan_v1_553", "أَقْصَى")):
            row = next(x for x in self.prefix if x["id"] == id_)
            self.assertEqual(row["arabic"], lemma)
            self.assertNotIn(canon(lemma), self.byword)
        self.assertIn(canon("أَقْدَمَ"), self.byword)
        self.assertIsNone(detached["source_provenance"]["pdf_page"])

    def test_attested_source_meanings_added_without_fake_verb_homonyms(self):
        expected={
            "أَفَاضَ": ("عَرَفَاتٍ",),
            "أَفْتَى": ("الرُّؤْيَا",),
            "أَقْرَضَ": ("الصَّدَقَةُ",),
            "أَقْلَعَ": ("التَّدْخِينِ",),
            "أَكَبَّ": ("الْعَمَلِ",),
        }
        for lemma,fragments in expected.items():
            with self.subTest(lemma=lemma):
                e=self.byword[canon(lemma)]
                r=self.review[canon(lemma)]
                data=" ".join([e["meaning_ar"],*e["additional_meanings_ar"],e["usage_note_ar"]])
                overlay=" ".join([v["ar"] for v in r["definition"]+r["important"]])
                for part in fragments:
                    self.assertIn(canon(part),canon(data))
                    self.assertIn(canon(part),canon(overlay))
                self.assertEqual(e["examples_ar"],[v["ar"] for v in r["examples"]])

if __name__=="__main__":
    unittest.main()
