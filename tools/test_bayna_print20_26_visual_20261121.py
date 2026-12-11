#!/usr/bin/env python3
"""Check that printed pages 20-26 are inventoried without inventing lexical cards.

PDF 24-25 are illustrated anatomy diagrams, not ordinary dictionary-headword
pages. PDF 26-30 contain 122 headwords. The inventory verifies spelling/ID
mapping only; it does not certify independently authored Arabic examples.
"""
import json
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets/data/entries_bayna_scan_verified_20261112.json"
AUDIT = ROOT / "research/dictionary_sources/printed_pages20_26_anatomy_and_headwords_20261121.json"
PDF_SHA = "a2d98cbf6cd309bac2ac072e09679260b1fa20dec0af4cfa7ddf82d7fae2f995"


def nfc(value):
    return unicodedata.normalize("NFC", value)


class PrintedPagesTwentyThroughTwentySix(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = json.loads(AUDIT.read_text(encoding="utf-8"))
        cls.source = json.loads(SOURCE.read_text(encoding="utf-8"))["entries"]

    def test_exact_pdf_provenance_and_separate_page_kinds(self):
        a = self.audit
        self.assertEqual(a["scan_sha256"], PDF_SHA)
        self.assertEqual(a["pdf_to_print_page_offset"], 4)
        self.assertEqual([p["pdf_page"] for p in a["illustration_pages"]], [24, 25])
        self.assertEqual([p["pdf_page"] for p in a["lexicon_pages"]], [26, 27, 28, 29, 30])
        for p in [*a["illustration_pages"], *a["lexicon_pages"]]:
            self.assertEqual(p["printed_page"], p["pdf_page"] - 4)

    def test_two_anatomy_diagrams_are_labelled_not_claimed_as_lexical_cards(self):
        pages = self.audit["illustration_pages"]
        self.assertEqual([len(p["labels"]) for p in pages], [30, 18])
        self.assertEqual(sum(len(p["labels"]) for p in pages), 48)
        self.assertTrue(all(p["kind"] == "anatomical_illustration" for p in pages))
        for p in pages:
            self.assertTrue(p["labels_are_not_independently_validated_dictionary_entries"])
            for x in p["labels"]:
                self.assertIn(x["side"], ("left", "right"))
                self.assertEqual(nfc(x["text"]), x["text"])
                self.assertNotIn("source_entry_id", x)
        self.assertFalse(any(isinstance(x["source_provenance"]["pdf_page"],int) and 24 <= x["source_provenance"]["pdf_page"] <= 25 for x in self.source))

    def test_all_122_headwords_resolve_to_existing_source_ids(self):
        a = self.audit
        self.assertEqual(a["existing_lexicon_headwords_total"], 122)
        self.assertEqual([len(p["headings"]) for p in a["lexicon_pages"]], [23, 27, 23, 25, 24])
        source_by_id = {x["id"]: x for x in self.source}
        def historical_page(x):
            prov = x["source_provenance"]
            if x["id"] in {"bayna_scan_v1_503", "bayna_scan_v1_523", "bayna_scan_v1_543", "bayna_scan_v1_548", "bayna_scan_v1_553"}:
                self.assertIsNone(prov["pdf_page"])
                return prov["misattribution_history"]["pdf_page"]
            return prov["pdf_page"]

        registered_ids = set()
        for p in a["lexicon_pages"]:
            # The later verified relocation of ID 435 is tracked in its own regression test.
            original_page = [x for x in self.source if historical_page(x) == p["pdf_page"]
                             and x["id"] != "bayna_scan_v1_435"]
            self.assertEqual(len(original_page), len(p["headings"]))
            self.assertEqual([x["id"] for x in original_page], [x["existing_scan_id"] for x in p["headings"]])
            for i, h in enumerate(p["headings"], 1):
                self.assertEqual(h["position"], i)
                self.assertEqual(h["comparison_status"], "printed_base_letters_compared_full_harakat_recheck_pending")
                x = source_by_id[h["existing_scan_id"]]
                self.assertNotIn(x["id"], registered_ids)
                registered_ids.add(x["id"])
                self.assertEqual(historical_page(x), p["pdf_page"])
                self.assertEqual(nfc(h["headword"]), nfc(x["arabic"]))
        self.assertEqual(len(registered_ids), 122)

    def test_no_unjustified_grammar_example_or_irab_approval(self):
        for p in self.audit["lexicon_pages"]:
            for h in p["headings"]:
                self.assertEqual(h["examples_status"], "independently_authored_pending_i3rab_review")
        self.assertFalse(self.audit["certifies_independent_grammar_or_examples"])
        self.assertEqual(self.audit["corpus_data_files_modified"], [])

    def test_editorial_queue_counts_are_measured_not_fabricated(self):
        selected = [x for x in self.source
                    if x["id"] != "bayna_scan_v1_435" and isinstance(x["source_provenance"]["pdf_page"],int)
                    and 26 <= x["source_provenance"]["pdf_page"] <= 30]
        measured = {
            "one_grammar_line": sum(len(x.get("grammar", [])) == 1 for x in selected),
            "one_example_sentence": sum(len(x.get("examples_ar", [])) == 1 for x in selected),
            "zero_collocations": sum(not x.get("collocations") for x in selected),
            "zero_synonyms": sum(not x.get("synonyms") for x in selected),
            "zero_antonyms": sum(not x.get("antonyms") for x in selected),
            "additional_meaning_records": sum(bool(x.get("additional_meanings_ar")) for x in selected),
        }
        # These 31 dated rows now have expanded grammar; three have a new
        # separately labelled sense. All other historical counters remain intact.
        expected = dict(self.audit["source_editorial_queue_summary"])
        expected["one_grammar_line"] -= 31
        expected["additional_meaning_records"] += 3
        # Four cards on print page 22 were then rechecked against the scan.
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 2
        expected["additional_meaning_records"] += 3
        # Four further cards: media, announcement, announce, and higher.
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 4
        expected["additional_meaning_records"] += 3
        # Right column completed: ages, development, and depths.
        expected["one_example_sentence"] -= 3
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 2
        expected["additional_meaning_records"] += 2
        # Left column opens with works, paternal uncles, and poor sight.
        expected["one_example_sentence"] -= 3
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 1
        expected["additional_meaning_records"] += 1
        # Three further original page-22 IDs; relocated ID 435 is separate.
        expected["one_example_sentence"] -= 3
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 2
        expected["additional_meaning_records"] += 2
        # Three more original scan IDs; the restored goat plural is separate.
        expected["one_example_sentence"] -= 3
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 1
        # Final three original entries on print 22.
        expected["one_example_sentence"] -= 3
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 2
        expected["additional_meaning_records"] += 2
        # Four initial rechecks on printed page 23.
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 2
        # Four cards on page 23, including the nominal/verb pair.
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 2
        expected["additional_meaning_records"] += 1
        # Four cards on page 23, from covers to shackles.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 3
        expected["additional_meaning_records"] += 2
        # Four cards on page 23, including the left-column continuation.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 4
        expected["additional_meaning_records"] += 3
        # Four initial complete entries in the left column.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 3
        expected["additional_meaning_records"] += 1
        # Final seven reviewed heads on printed page 23.
        expected["one_grammar_line"] -= 7
        expected["one_example_sentence"] -= 6
        expected["zero_synonyms"] -= 6
        expected["zero_antonyms"] -= 4
        expected["additional_meaning_records"] += 2
        # First two reviewed heads on printed page 24.
        expected["one_grammar_line"] -= 2
        expected["one_example_sentence"] -= 2
        expected["zero_synonyms"] -= 2
        expected["additional_meaning_records"] += 1
        # Four page-24 cards reread; ID 503 is no longer counted as page-backed.
        expected["one_grammar_line"] -= 5
        expected["one_example_sentence"] -= 5
        expected["zero_collocations"] -= 1
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 3
        expected["additional_meaning_records"] += 3
        # Five remaining heads in the right column of printed page 24.
        expected["one_grammar_line"] -= 5
        expected["one_example_sentence"] -= 5
        expected["zero_synonyms"] -= 5
        expected["zero_antonyms"] -= 5
        expected["additional_meaning_records"] += 4
        # Four initial heads in the left column of printed page 24.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 4
        expected["additional_meaning_records"] += 2
        # Four rechecked heads on the lower half of printed page 24.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 2
        expected["additional_meaning_records"] += 3
        # Final two page-backed cards; ID 523 no longer has a page claim.
        expected["one_grammar_line"] -= 3
        expected["one_example_sentence"] -= 3
        expected["zero_collocations"] -= 1
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 3
        expected["additional_meaning_records"] += 1
        # Four initial heads on printed page 25.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 3
        expected["additional_meaning_records"] += 3
        # Five fully rechecked heads in the right column of printed page 25.
        expected["one_grammar_line"] -= 5
        expected["one_example_sentence"] -= 5
        expected["zero_synonyms"] -= 5
        expected["zero_antonyms"] -= 4
        expected["additional_meaning_records"] += 2
        # Four further heads through أَقَالَ in the right column of page 25.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 2
        # Final two heads of the right column; both already had several examples.
        expected["zero_synonyms"] -= 2
        expected["zero_antonyms"] -= 2
        # First four heads of the left column of printed page 25.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 3
        expected["additional_meaning_records"] += 1
        # Final six historical entries on p. 25, including two revoked attributions.
        expected["one_grammar_line"] -= 6
        expected["one_example_sentence"] -= 6
        expected["zero_collocations"] -= 2
        expected["zero_synonyms"] -= 6
        expected["zero_antonyms"] -= 5
        expected["additional_meaning_records"] += 2
        # First four heads of printed page 26.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 4
        expected["zero_antonyms"] -= 1
        expected["additional_meaning_records"] += 1
        # Four more heads of p. 26, including the detached elative أقصى.
        expected["one_grammar_line"] -= 4
        expected["one_example_sentence"] -= 4
        expected["zero_collocations"] -= 1
        expected["zero_synonyms"] -= 3
        expected["zero_antonyms"] -= 2
        expected["additional_meaning_records"] += 2
        # Final five heads of the right-hand column of printed p. 26.
        expected["one_grammar_line"] -= 5
        expected["one_example_sentence"] -= 4
        expected["zero_synonyms"] -= 5
        expected["zero_antonyms"] -= 4
        expected["additional_meaning_records"] += 2
        # First five heads of the left-hand column of printed p. 26.
        expected["one_grammar_line"] -= 5
        expected["one_example_sentence"] -= 5
        expected["zero_synonyms"] -= 5
        expected["zero_antonyms"] -= 3
        # Final six heads of printed p. 26.
        expected["one_grammar_line"] -= 6
        expected["one_example_sentence"] -= 6
        expected["zero_synonyms"] -= 6
        expected["zero_antonyms"] -= 4
        expected["additional_meaning_records"] += 4
        # Textbook 2.2 verifies the collocations of existing أُغْمِيَ and أَفَاقَ.
        expected["zero_collocations"] -= 2
        # Textbook 2.3 verifies the collocations of existing أَفْرَاد on PDF 91.
        expected["zero_collocations"] -= 1
        # Textbook 2.4 adds the attested city-size construction of أَكْبَرُ on PDF 113.
        expected["zero_collocations"] -= 1
        # Textbook 2.5 gives an attested age phrase for أَعْمَار on PDF 139.
        expected["zero_collocations"] -= 1
        # Textbook 2.6 verifies the conduct sense of أَفْسَدَ on PDF 153.
        expected["zero_collocations"] -= 1
        # Textbook 2.8 adds collocations to the existing elative أَعْظَمُ.
        expected["zero_collocations"] -= 1
        # Textbook 2.9 supplies a monetary-wealth collocation for أَغْنِيَاءُ.
        expected["zero_collocations"] -= 1
        # Textbook 2.12 verifies the figurative collocation of the elative أَغْلَى.
        expected["zero_collocations"] -= 1
        # Textbook 2.15 adds an activity collocation to أَعْمَالٌ.
        expected["zero_collocations"] -= 1
        # Textbook 3.2 adds the attested greeting phrase to إِفْشَاءٌ.
        expected["zero_collocations"] -= 1
        # Level 4 unit 7 added context collocations for both established plural cards.
        expected["zero_collocations"] -= 2
        # Unit 8 adds an independently reviewed collocation for this card.
        iftaa = next(x for x in selected if x["id"] == "bayna_scan_v1_501")
        self.assertIn("دَارُ الْإِفْتَاءِ", iftaa["collocations"])
        expected["zero_collocations"] -= 1
        # Level 4 unit 11 links two formerly empty collocation fields to the lesson.
        for wid, phrase in (
            ("bayna_scan_v1_458", "أَعْلَى الظَّهْرِ"),
            ("bayna_scan_v1_571", "أَكَبَّ عَلَيْهِ يُقَبِّلُهُ"),
        ):
            row = next(x for x in selected if x["id"] == wid)
            self.assertIn(phrase, row["collocations"])
        expected["zero_collocations"] -= 2
        self.assertEqual(measured, expected)


    def test_known_form_distinctions_preserved(self):
        rows = {h["existing_scan_id"]: h["headword"]
                for p in self.audit["lexicon_pages"] for h in p["headings"]}
        self.assertEqual(rows["bayna_scan_v1_490"], "أُغْمِيَ")
        self.assertEqual(rows["bayna_scan_v1_550"], "أَقْسَطَ")
        self.assertEqual(rows["bayna_scan_v1_549"], "أَقْسَاطٌ")
        self.assertEqual(rows["bayna_scan_v1_537"], "أَقَامَ")
        self.assertEqual(rows["bayna_scan_v1_538"], "إِقَامَةٌ")


if __name__ == "__main__":
    unittest.main()
