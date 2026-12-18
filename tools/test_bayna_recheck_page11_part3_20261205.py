import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class RecheckPageElevenPartThree(unittest.TestCase):
    def test_scoped_revisions_preserve_ids_and_agree_with_overlay(self):
        def index(file, key):
            return {r[key]: r for r in json.loads((DATA / (file + '.json')).read_text())['entries']}
        original = index('entries_bayna_scan_verified_20261112', 'id')
        overlay = index('reviewed_articles_v1', 'arabic')
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        expected = [
            (226, "أَرْوَعُ", "antonyms", "أَقَلُّ رَوْعَةً"),
            (227, "أَرْوِقَةٌ", "grammar", "رُوَاقٌ"),
            (228, "أَرْيَافٌ", "antonyms", "مَدَائِنُ"),
            (229, "أَرِيكَةٌ", "additional_meanings_ar", "حَجَلَةٍ"),
        ]
        for n, word, field, marker in expected:
            with self.subTest(word=word):
                raw = original[f'bayna_scan_v1_{n:03}']
                self.assertEqual(raw['arabic'], word)
                self.assertIn(marker, ' '.join(raw[field]))
                expected_examples = [r['ar'] for r in overlay[word]['examples']]
                if word == "أَرْوِقَةٌ":
                    self.assertIn("سَكَنَ بَعْضُ الطُّلَّابِ فِي أَرْوِقَةِ الْأَزْهَرِ.", expected_examples)
                    self.assertEqual(len(expected_examples), 3)
                    self.assertEqual(raw["visual_verification"]["examples_status"],
                                     "independently_authored_and_i3rab_reviewed")
                    ref, = raw['book_references']
                    self.assertEqual((ref['pdf_glossary_page'], ref['printed_glossary_position'],
                                      ref['pdf_lesson_page']), (219, 3, 119))
                self.assertEqual(raw['examples_ar'], expected_examples)
                self.assertRegex(ledger, rf'{word}\t[^\n]*\t11/15\tyes\tchecked_2026-12-05\n')
