import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'assets/data'


class SpongeVowels(unittest.TestCase):
    def test_print_and_independent_vowel_evidence_are_preserved(self):
        def row(file, key, value):
            data = json.loads((DATA / (file + '.json')).read_text())
            return next(e for e in data['entries'] if e.get(key) == value)

        spelling = 'إِسْفَنْجٌ'
        raw = row('entries_bayna_scan_verified_20261112', 'id', 'bayna_scan_v1_272')
        review = row('reviewed_articles_v1', 'arabic', spelling)
        self.assertEqual(raw['arabic'], spelling)
        self.assertEqual(raw['visual_verification'], review['visual_verification'])
        self.assertEqual(raw['visual_verification']['printed_headword'], 'إِسْفِنْج')
        self.assertEqual(raw['visual_verification']['printed_definition_name'], 'الْإِسْفَنْج')
        self.assertEqual(raw['visual_verification']['examples_status'], 'independently_authored_and_i3rab_reviewed')
        self.assertEqual(raw['sources'], review['source_urls'])
        self.assertIn('https://dictionary.cambridge.org/us/dictionary/english-arabic/sponge', raw['sources'])
        self.assertTrue(any('Arabic-English-bilingual-visual-dictionary-PDFDrive-.pdf#page=68' in source for source in raw['sources']))
        self.assertIn('إِسْفِنْجٌ', raw['usage_note_ar'])
        self.assertEqual(raw['usage_note_ar'], review['important'][0]['ar'])
        self.assertEqual(raw['examples_ar'], [e['ar'] for e in review['examples']])
        self.assertEqual(raw['synonyms'], [])
        self.assertEqual(raw['antonyms'], [])
        ledger = (ROOT / 'docs/DICTIONARY_RECHECK_QUEUE_20261205.tsv').read_text()
        self.assertIn(f'{spelling}\tbayna_scan_v1_272\t13/17\tyes\tchecked_2026-12-18\n', ledger)
