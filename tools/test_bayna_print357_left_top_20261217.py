import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print357LeftTop(unittest.TestCase):
    def test_corrected_quran_text_keeps_exact_print_variant_as_evidence(self):
        a,b=rows('entries_bayna_print357_left_top_20261217.json')
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَصِيرٌ','نِضَالٌ'])))
        self.assertTrue(a['examples_ar'][2].startswith(n('لَقَدْ تَابَ')))
        self.assertTrue(a['source_provenance']['printed_quran_excerpt_as_seen'].startswith(n('قَدْ تَابَ')))
        self.assertEqual(a['source_provenance']['quran_references'],['2:270','3:192','5:72','9:117'])
        self.assertEqual(a['example_evidence'][2],'quran_excerpt_corrected_from_print')
        self.assertEqual(b['source_provenance']['cross_reference'],n('نَاضَلَ'))
    def test_advice_aliases_keep_short_hadith_and_existing_ids(self):
        for f,k in [('entries_level3_11_12.json','l3u11_025'),('entries_level3_15_16.json','l3u15_002'),('entries_level3_13_14.json','l3u13_015')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['example_evidence'][1],'printed_hadith_excerpt_sahih_muslim_55a')
            self.assertEqual(e['examples_ar'][1],n('الدِّينُ النَّصِيحَةُ.'))
            self.assertIn(n('أَوْسَعُ مِنْ مُجَرَّدِ إِبْدَاءِ الْمَشُورَةِ'),e['usage_note_ar'])
