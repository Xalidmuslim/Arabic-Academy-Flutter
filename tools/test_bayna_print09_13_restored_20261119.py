#!/usr/bin/env python3
"""Restore only 15 truly absent, print-verified headwords on PDF 13-17.

Tests preserve old IDs and source boundaries. They DO NOT certify invented
examples' i'rab or any unverifiable synonym or form.
"""
import json
import re
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "assets/data"
TARGET = "assets/data/entries_bayna_print09_13_restored_20261119.json"
SOURCE_SHA = "a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995"
EXPECTED = [
    ("أَذْوَاقٌ", 13), ("آذَى", 13), ("أَذًى", 13), ("أَرَاكٌ", 13),
    ("أَرَاكَةٌ", 13), ("أَرْبَعُ", 13), ("أَرْبَعَةَ عَشَرَ", 13),
    ("أَرْسُنٌ", 14), ("أَرْطَالٌ", 14), ("أَرْطَبَ", 14),
    ("أُسَرٌ", 16), ("إِسْرَائِيلُ", 16),
    ("أَسِرَّةٌ", 17), ("أَسْرَعُ", 17), ("إِسْكَافٌ", 17)
]

def nfc(x):
    return unicodedata.normalize("NFC", x)

class PrintedNineThirteenRestorations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = json.loads((ROOT / TARGET).read_text(encoding="utf8"))["entries"]
        cls.manifest = json.loads((DATA / "corpus_manifest.json").read_text(encoding="utf8"))["files"]
        cls.review = json.loads((DATA / "reviewed_articles_v1.json").read_text(encoding="utf8"))["entries"]

    def test_exactly_15_new_entries_with_original_pages(self):
        self.assertIn(TARGET, self.manifest)
        self.assertEqual(len(self.items), 15)
        self.assertEqual([(nfc(x["arabic"]), x["source_provenance"]["pdf_page"])
                          for x in self.items], [(nfc(w), p) for w, p in EXPECTED])
        self.assertEqual([x["id"] for x in self.items],
                         [f"bayna_print09_13_restored_20261119_{n:03d}"
                          for n in range(1, 16)])
        self.assertEqual(len({x["id"] for x in self.items}), len(self.items))

    def test_evidence_boundaries_and_quality(self):
        overlay = {nfc(x["arabic"]): x for x in self.review}
        for x in self.items:
            with self.subTest(word=x["arabic"]):
                prov, proof = x["source_provenance"], x["visual_verification"]
                self.assertEqual(prov["scan_sha256"], SOURCE_SHA)
                self.assertEqual(proof["scan_sha256"], SOURCE_SHA)
                self.assertEqual(prov["printed_page"], prov["pdf_page"] - 4)
                self.assertEqual(proof["pdf_page"], prov["pdf_page"])
                four_rooms = x["id"] == "bayna_print09_13_restored_20261119_006"
                if not four_rooms:
                    self.assertIn("pending", proof["examples_status"])
                if four_rooms:
                    self.assertEqual(proof["examples_status"], "editorial_examples_i3rab_reviewed_separately")
                    self.assertEqual(x["example_evidence"],
                                     ["editorial_example_i3rab_reviewed"] * len(x["examples_ar"]))
                    ref, = x["book_references"]
                    self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                            "printed_lesson_page", "pdf_lesson_page")),
                                     (1, 1, 3, "print_textbook_lesson_word", 66, 88))
                    self.assertNotIn("printed_glossary_position", ref)
                    self.assertEqual(ref["printed_headword"], "أَرْبَعُ")
                elif x["id"] == "bayna_print09_13_restored_20261119_007":
                    # Independent textbook index evidence, not lexicon scan provenance.
                    refs = x["book_references"]
                    self.assertEqual(len(refs), 1)
                    self.assertEqual(
                        tuple(refs[0][key] for key in ("book", "part", "chapter",
                                                      "source_type", "printed_glossary_position",
                                                      "pdf_lesson_page")),
                        (1, 2, 14, "print_textbook_index_position", 3, 165),
                    )
                elif x["id"] == "bayna_print09_13_restored_20261119_014":
                    # The elative retains its lexicon evidence and a single verified
                    # textbook reference. The homographic verb is not indexed here.
                    refs = x["book_references"]
                    self.assertEqual(len(refs), 1)
                    self.assertEqual(
                        tuple(refs[0][key] for key in ("book", "part", "chapter",
                                                      "source_type", "printed_glossary_position",
                                                      "printed_lesson_page", "pdf_lesson_page")),
                        (2, 2, 9, "print_textbook_index_position", 5, 245, 39),
                    )
                elif x["id"] == "bayna_print09_13_restored_20261119_010":
                    ref, = x["book_references"]
                    self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                            "printed_glossary_position", "pdf_glossary_page",
                                                            "printed_lesson_page", "pdf_lesson_page")),
                                     (3, 2, 11, "print_textbook_index_position", 2, 200, 247, 63))
                    self.assertEqual(ref["printed_headword"], "أَرْطَبَ")
                elif x["id"] == "bayna_print09_13_restored_20261119_002":
                    ref, = x["book_references"]
                    self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                            "printed_glossary_position", "pdf_glossary_page",
                                                            "printed_lesson_page", "pdf_lesson_page")),
                                     (3, 2, 12, "print_textbook_index_position", 6, 200, 267, 83))
                    self.assertEqual(ref["printed_headword"], "آذَى / يُؤْذِي")
                elif x["id"] == "bayna_print09_13_restored_20261119_011":
                    ref, = x["book_references"]
                    self.assertEqual(tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                            "printed_glossary_position", "pdf_glossary_page",
                                                            "printed_lesson_page", "pdf_lesson_page")),
                                     (4, 1, 1, "print_textbook_index_position", 5, 218, 3, 21))
                    self.assertEqual(ref["printed_headword"], "الْأُسَرُ")
                else:
                    u10 = {"bayna_print09_13_restored_20261119_003": (2, "الأَذَى"), "bayna_print09_13_restored_20261119_004": (3, "الأَراكِ")}
                    if x["id"] in u10:
                        ref, = x["book_references"]
                        pos, head = u10[x["id"]]
                        self.assertEqual(
                            tuple(ref[k] for k in ("book", "part", "chapter", "source_type",
                                                   "printed_glossary_position", "printed_headword",
                                                   "pdf_glossary_page", "pdf_lesson_page")),
                            (4, 2, 10, "print_textbook_index_position", pos, head, 218, 43),
                        )
                    else:
                        self.assertEqual(x["book_references"], [])
                self.assertTrue(x["meaning_ar"])
                self.assertGreaterEqual(len(x["grammar"]), 2)
                self.assertGreaterEqual(len(x["examples_ar"]), 2)
                self.assertGreaterEqual(len(x["collocations"]), 1)
                self.assertTrue(x["usage_note_ar"])
                # Old scans certify the headings, not the editorial relations.
                # Independently sourced, sense-specific relations may now be added.
                relations = {
                    "أَذْوَاقٌ": (("مُيُولٌ", "مَلَكَاتُ التَّذَوُّقِ"), ()),
                    "آذَى": (("ضَرَّ", "أَسَاءَ إِلَيْهِ"), ("نَفَعَهُ", "أَحْسَنَ إِلَيْهِ")),
                    "أَذًى": (("ضَرَرٌ", "مَكْرُوهٌ"), ("نَفْعٌ", "سَلَامَةٌ")),
                    "أَرَاكٌ": (("شَجَرُ السِّوَاكِ",), ()),
                    "أَرَاكَةٌ": (("شَجَرَةُ أَرَاكٍ",), ()),
                    "أَرْسُنٌ": (("أَرْسَانٌ", "أَزِمَّةٌ"), ()),
                    "أَرْطَبَ": (("رَطُبَ", "بَلَّ"), ("جَفَّفَ",)),
                    "أُسَرٌ": (("عَائِلَاتٌ", "فِرَقٌ"), ()),
                    "أَسِرَّةٌ": (("سُرُرٌ",), ()),
                    "أَسْرَعُ": (("أَكْثَرُ سُرْعَةً",), ("أَبْطَأُ",)),
                    "إِسْكَافٌ": (("إِسْكَافِيٌّ",), ()),
                }
                for field, column in (("synonyms", 0), ("antonyms", 1)):
                    expected = relations.get(nfc(x["arabic"]), ((), ()))[column]
                    self.assertEqual(len(x[field]), len(expected))
                    for marker, evidence in zip(expected, x[field]):
                        self.assertTrue(evidence.startswith(marker), evidence)
                        self.assertTrue(x["sources"])
                texts = [x["arabic"], x["meaning_ar"], x["usage_note_ar"],
                         *x["grammar"], *x["examples_ar"], *x["collocations"],
                         *x["additional_meanings_ar"], *x["synonyms"], *x["antonyms"]]
                for word in texts:
                    self.assertEqual(word, nfc(word))
                    self.assertFalse(re.search(r"[A-Za-z\u0400-\u04ff]", word))
                rv = overlay[nfc(x["arabic"])]
                self.assertEqual(rv["source_pdf_page"], prov["pdf_page"])
                self.assertEqual(rv["visual_verification"], proof)
                self.assertEqual([e["ar"] for e in rv["examples"]], x["examples_ar"])
                self.assertEqual([g["ar"] for g in rv["grammar"]], x["grammar"])

    def test_no_id_loss_and_no_duplicate_vocalized_lemma(self):
        all_ids, all_words = [], []
        for file in self.manifest:
            for x in json.loads((ROOT / file).read_text(encoding="utf8"))["entries"]:
                all_ids.append(x["id"])
                all_words.append(nfc(x["arabic"]))
        self.assertEqual(len(all_ids), len(set(all_ids)))
        for new in self.items:
            self.assertEqual(all_words.count(nfc(new["arabic"])), 1)
        for old_id in ("bayna_scan_v1_179", "bayna_scan_v1_204",
                       "bayna_scan_v1_259", "bayna_scan_v1_276",
                       "bayna_scan_v1_286", "bayna_scan_v1_266",
                       "bayna_scan_print_restored_20261114_001"):
            self.assertIn(old_id, all_ids)

    def test_vowel_sensitive_entries_remain_distinct(self):
        wanted = {nfc(x["arabic"]) for x in self.items}
        self.assertIn(nfc("أَسْرَعُ"), wanted)
        self.assertNotIn(nfc("أَسْرَعَ"), wanted)
        self.assertIn(nfc("أُسَرٌ"), wanted)
        self.assertNotIn(nfc("أَسْرٌ"), wanted)
        self.assertIn(nfc("إِسْكَافٌ"), wanted)
        self.assertNotIn(nfc("إِسْكَانٌ"), wanted)

if __name__ == "__main__":
    unittest.main()
