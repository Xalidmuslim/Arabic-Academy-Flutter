import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'

def n(s):
    return u.normalize('NFC', s)

def rows(f):
    return json.loads((D / f).read_text())['entries']

def one(f, k):
    return next(x for x in rows(f) if x['id'] == k)

class Print360RightEnd(unittest.TestCase):
    def test_influence_and_plural_restored_separately(self):
        a,b = rows('entries_bayna_print360_right_end_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b)], list(map(n, ['نُفُوذٌ','نُفُوسٌ'])))
        self.assertIn(n('نَفَاذُ الْقَرَارِ'), a['usage_note_ar'])
        self.assertEqual(b['source_provenance']['cross_reference'], n('نَفْسٌ'))
        self.assertIn(n('أَنْفَاسٌ'), b['usage_note_ar'])

    def test_legacy_links_and_exact_excerpt(self):
        for f,i in [('entries_level4_draft_03_04.json','l4draft04_010'),('entries.json','l2u03_019'),('entries_level4_draft_09_10.json','l4u10_003')]:
            a = one(f,i)
            self.assertTrue(a['book_references'])
            self.assertEqual(a['source_provenance']['quran_reference'],'2:270')
            self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt')
            self.assertTrue(a['examples_ar'][1].endswith(n('يَعْلَمُهُ')))
        b = one('entries_bayna_textbook_v3u07_20261210.json','bayna_textbook_v3u07_041')
        self.assertTrue(b['source_provenance']['final_example_continues_in_left_column'])
        self.assertTrue(b['examples_ar'][2].endswith(n('مِنْ بَلَدِهِمْ.')))
        self.assertIn(n('يَنْفُوهُ'),b['usage_note_ar'])
