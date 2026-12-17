import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def entry(f,k): return next(e for e in rows(f) if e['id']==k)
def n(x): return normalize('NFC',x)

class Print370RightTail(unittest.TestCase):
    def test_interrogative_is_not_appearance_verb(self):
        e=entry('entries.json','l1u4_028')
        v,=rows('entries_bayna_print370_right_tail_20261217.json')
        self.assertEqual(e['arabic'],'هَلْ')
        self.assertEqual(v['arabic'],n('هَلَّ'))
        self.assertEqual(e['source_provenance']['quran_reference'],'88:1')
        self.assertEqual(e['examples_ar'][1],n('هَلْ أَتَاكَ حَدِيثُ الْغَاشِيَةِ'))
        self.assertEqual(e['example_evidence'][1],'printed_quran_full_verse')

    def test_urging_is_scoped_to_present_example(self):
        e=entry('entries_bayna_textbook_v3u09_20261210.json','bayna_textbook_v3u09_051')
        self.assertEqual(e['examples_ar'][:2],list(map(n,['هَلَّا آمَنْتَ!','هَلَّا تُؤْمِنُ؟'])))
        self.assertIn(n('اللَّوْمُ'),e['usage_note_ar'])

    def test_crescent_excerpt_and_both_legacy_ids(self):
        e=entry('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_021')
        v=entry('entries_editorial_astronomy_20261026.json','editorial_astronomy_20261026_065')
        self.assertEqual(e['arabic'],v['arabic'])
        self.assertEqual(e['examples_ar'][1],n('يَسْأَلُونَكَ عَنِ الْأَهِلَّةِ'))
        self.assertEqual(e['source_provenance']['quran_reference'],'2:189')
        self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
