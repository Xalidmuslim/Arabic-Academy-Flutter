import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'
F = 'entries_bayna_print371_right_tail_20261217.json'

def n(s):
    return normalize('NFC', s)

class Print371RightTail(unittest.TestCase):
    def setUp(self):
        manifest = json.loads((D / 'corpus_manifest.json').read_text())
        self.assertIn('assets/data/' + F, [p for v in manifest.values() if isinstance(v, list) for p in v])
        self.rows = json.loads((D / F).read_text())['entries']

    def test_exact_five_headwords_and_scan_coordinates(self):
        self.assertEqual([x['arabic'] for x in self.rows],
                         list(map(n, ['هَمَلَ', 'هِمَمٌ', 'هَمْهَمَ', 'هُنَّ', 'هَنٌ'])))
        self.assertEqual(len({x['id'] for x in self.rows}), 5)
        for e in self.rows:
            for field in ('source_provenance', 'visual_verification'):
                s = e[field]
                self.assertEqual((s['printed_page'], s['pdf_page'], s['print_column'], s['print_segment']),
                                 (371, 374, 'right', 'right_tail'))

    def test_both_vowel_forms_and_plural_reference(self):
        h, plural = self.rows[:2]
        self.assertIn(n('يَهْمِلُ'), h['grammar'][0])
        self.assertIn(n('يَهْمُلُ'), h['grammar'][0])
        self.assertEqual(h['source_provenance']['printed_present'], n('يَهْمِلُ'))
        self.assertEqual(plural['source_provenance']['cross_reference'], n('هِمَّةٌ'))

    def test_pronoun_exact_quran_excerpt_not_confounded_with_noun(self):
        pron, noun = self.rows[3:]
        self.assertEqual(pron['source_provenance']['quran_reference'], '2:187')
        self.assertEqual(pron['examples_ar'][1], n('هُنَّ لِبَاسٌ لَكُمْ وَأَنْتُمْ لِبَاسٌ لَهُنَّ'))
        self.assertEqual(pron['example_evidence'][1], 'printed_quran_excerpt')
        self.assertEqual(noun['source_provenance']['continues_on_column'], 'left')
        self.assertEqual(noun['example_evidence'][0], 'printed_hadith_excerpt_source_checked')
        self.assertNotIn(n('وَلَا تَكْنُوا'), noun['examples_ar'][0])
        self.assertIn(n('النَّقْصُ'), noun['grammar'][0])
