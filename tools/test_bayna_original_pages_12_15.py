#!/usr/bin/env python3
"""Source-image audit contract: original printed pages 12–15 (PDF 16–19).

This checks documented visual evidence and preserves original lexical IDs.
It does not certify independently authored example sentences or fully
reproduce a human comparison with the printed page.
"""
import json
import unicodedata
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"assets/data"
SHA="a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995"
COUNTS={16:29,17:20,18:26,19:30}
OK_STATUS="print_headword_and_visible_vowels_compared_examples_unchecked"
MISMATCH_STATUS="source_headword_mismatch_requires_relocation"
OTHER_MISMATCHES={"أَسِنَّةٌ": "أَسْنِمَة", "إِسْكَانٌ": "إِسْكَاف", "أَشْبَهُ": "أَشْبَهَ"}

def canon(s):
    return unicodedata.normalize("NFC",s)

class OriginalPrintedPages12To15(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=json.loads((DATA/"entries_bayna_scan_verified_20261112.json").read_text(encoding="utf-8"))["entries"]
        cls.subset=[e for e in cls.rows if e["source_provenance"]["pdf_page"] in COUNTS]
        cls.overlays={canon(e["arabic"]):e for e in json.loads((DATA/"reviewed_articles_v1.json").read_text(encoding="utf-8"))["entries"]}

    def test_109_source_records_have_exact_page_provenance(self):
        self.assertEqual(len(self.subset),105)
        self.assertEqual(len({canon(e["arabic"]) for e in self.subset}),105)
        for p,count in COUNTS.items():
            self.assertEqual(sum(e["source_provenance"]["pdf_page"]==p for e in self.subset),count)

    def test_visual_status_per_entry_and_honest_example_scope(self):
        for e in self.subset:
            with self.subTest(lemma=e["arabic"]):
                proof=e["visual_verification"]
                page=e["source_provenance"]["pdf_page"]
                self.assertEqual(proof["scan_sha256"],SHA)
                self.assertEqual(proof["pdf_page"],page)
                self.assertEqual(proof["printed_page"],page-4)
                if e["id"] == "bayna_scan_v1_259":
                    self.assertEqual(e["arabic"], "أَسْرٌ")
                    self.assertEqual(proof["status"], "printed_form_attested_within_article")
                    self.assertEqual(proof["printed_headword"], "أَسَرَ")
                    self.assertEqual(proof["attested_form"], "أَسْرًا")
                    self.assertEqual(proof["examples_status"], "independently_authored_and_i3rab_reviewed")
                    self.assertEqual(proof["previous_standalone_attribution"]["printed_headword"], "أُسَر")
                    self.assertEqual(self.overlays[canon(e["arabic"])]["visual_verification"], proof)
                    continue
                if e["id"] == "bayna_scan_v1_272":
                    self.assertEqual(proof["status"], "print_headword_and_definition_vowels_compared")
                    self.assertEqual(proof["printed_headword"], canon("إِسْفِنْج"))
                    self.assertEqual(proof["printed_definition_name"], canon("الْإِسْفَنْج"))
                    self.assertEqual(proof["examples_status"], "independently_authored_and_i3rab_reviewed")
                    self.assertEqual(self.overlays[canon(e["arabic"])]["visual_verification"], proof)
                    continue
                if e["id"] == "bayna_scan_v1_300":
                    self.assertEqual(proof["status"], "print_compared_masdar_attestation_open")
                    self.assertEqual(proof["printed_masdar_lettering"], "إسيا")
                    self.assertEqual(proof["examples_status"], "printed_and_editorial_examples_i3rab_reviewed")
                    self.assertEqual(self.overlays[canon(e["arabic"])]["visual_verification"], proof)
                    continue
                if e["id"] == "bayna_scan_v1_287":
                    self.assertEqual(proof["status"], "attested_print_kasra_modern_dictionary_fatha_retained")
                    self.assertEqual(proof["printed_headword"], canon("إِسْمِنْت"))
                    self.assertEqual(proof["examples_status"], "independently_authored_and_i3rab_reviewed")
                    self.assertEqual(self.overlays[canon(e["arabic"])]["visual_verification"], proof)
                    continue
                self.assertEqual(proof["examples_status"],"independently_authored_pending_separate_i3rab_review")
                if e["arabic"]=="أَسْمَعَ":
                    self.assertEqual(proof["status"],MISMATCH_STATUS)
                    self.assertEqual(proof["printed_headword"],"أَسْمَعُ")
                    self.assertIn("أَسْمَع",proof["note"])
                    self.assertEqual(e["source_provenance"]["text_status"],"unmatched_printed_lemma_source_page_17_relocation_required")
                elif e["arabic"] in OTHER_MISMATCHES:
                    self.assertEqual(proof["status"],MISMATCH_STATUS)
                    self.assertEqual(canon(proof["printed_headword"]),canon(OTHER_MISMATCHES[e["arabic"]]))
                    self.assertIn("unmatched_printed_lemma",e["source_provenance"]["text_status"])
                    self.assertNotEqual(canon(e["arabic"]),canon(proof["printed_headword"]))
                else:
                    self.assertEqual(proof["status"],OK_STATUS)
                self.assertEqual(self.overlays[canon(e["arabic"])]["visual_verification"],proof)

    def test_meaning_and_id_of_unmatched_verb_are_not_overwritten(self):
        row=next(e for e in self.rows if e["arabic"]=="أَسْمَعَ")
        self.assertEqual(row["id"],"bayna_scan_v1_286")
        self.assertIn("يُسْمِعُ"," ".join(row["grammar"]))
        self.assertIn("إِسْمَاعٌ"," ".join(row["grammar"]))
        self.assertIn("جَعَلَ",row["meaning_ar"])

    def test_original_has_distinct_asra3_comparative_not_only_the_verb(self):
        word=next(e for e in self.subset if e["arabic"]=="أَسْرَعَ")
        proof=word["visual_verification"]
        self.assertIn("أَسْرَعُ",proof["uncovered_source_headwords"])

    def test_original_fish_plural_has_correct_singular(self):
        fish=next(e for e in self.subset if e["arabic"]=="أَسْمَاكٌ")
        self.assertIn("سَمَكَةٍ",fish["grammar"][0])
        self.assertEqual(self.overlays[canon("أَسْمَاكٌ")]["grammar"][0]["ar"],fish["grammar"][0])

    def test_all_original_attested_secondary_senses_are_restored(self):
        expected = {
            "أَسْلَمَ": ("أَخْلَصَ", "سَلَّمَ", "تَرَكَهُ"),
            "أَشْرَفَ": ("قَارَبَ",),
            "أَشْفَقَ": ("حَذِرَهُ",),
        }
        for word, senses in expected.items():
            with self.subTest(lemma=word):
                row=next(e for e in self.subset if e["arabic"]==word)
                supplementary=" ".join(row["additional_meanings_ar"])
                overlay=" ".join(e["ar"] for e in self.overlays[canon(word)]["definition"])
                for sense in senses:
                    self.assertIn(canon(sense),canon(supplementary))
                    self.assertIn(canon(sense),canon(overlay))

    def test_printer_attested_asaba_secondary_sense(self):
        row=next(e for e in self.subset if e["arabic"]=="أَصَابَ")
        senses=" ".join(row["additional_meanings_ar"])
        self.assertIn("أَصَابَتْهُ",senses)
        self.assertIn("مُصِيبَةٌ",senses)
        review=self.overlays[canon("أَصَابَ")]
        self.assertIn("مُصِيبَةٌ"," ".join(x["ar"] for x in review["definition"]))

    def test_ashara_two_distinct_prepositional_usages(self):
        row=next(e for e in self.subset if e["arabic"]=="أَشَارَ")
        self.assertIn("أَشَارَ إِلَى",row["usage_note_ar"])
        self.assertIn("أَشَارَ عَلَيْهِ",row["usage_note_ar"])
        review=self.overlays[canon("أَشَارَ")]
        self.assertTrue(any("أَشَارَ عَلَيْهِ" in x["ar"] for x in review["important"]))

    def test_vocalized_homographs_not_collapsed(self):
        headwords={canon(e["arabic"]) for e in self.subset}
        for w in ("أُسْقُفٌ","أَسْقُفٌ","أَشْهَرُ","أَشْهَرَ","أَسْرَى"):
            self.assertIn(canon(w),headwords)
        self.assertNotEqual(canon("أُسْقُفٌ"),canon("أَسْقُفٌ"))
        self.assertNotEqual(canon("أَشْهَرُ"),canon("أَشْهَرَ"))
        sir=next(e for e in self.subset if e["arabic"]=="أَسْرَى")
        self.assertTrue(any("جَمْعًا لِأَسِيرٍ" in g for g in sir["grammar"]))

if __name__=="__main__":
    unittest.main()
