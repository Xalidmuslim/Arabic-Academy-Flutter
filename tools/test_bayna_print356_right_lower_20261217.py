import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print356RightLower(unittest.TestCase):
    def test_activity_keeps_aliases_and_contextual_antonyms(self):
        for f,k in [('entries.json','l2u02_005'),('entries_level3_01_02.json','l3u02_005'),('entries_level3_07_08.json','l3u07_013')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['source_provenance']['print_segment'],'lower')
            self.assertIn(n('بِالْأَنْشِطَةِ الرِّيَاضِيَّةِ'),e['examples_ar'][0])
            self.assertIn(n('فِي مُقَابَلَةِ الْحَيَوِيَّةِ'),e['antonyms'][0])
    def test_eruption_and_search_keep_exact_evidence(self):
        a,b=rows('entries_bayna_print356_right_lower_20261217.json')
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَشِبَ','نَشَدَ'])))
        self.assertIn('١٩١٤',a['examples_ar'][0])
        self.assertEqual(b['example_evidence'][1:3],['printed_hadith_excerpt_sahih_muslim_568a','printed_example_with_documented_lexical_difference'])
        self.assertTrue(b['examples_ar'][1].endswith(n('رَدَّهَا اللَّهُ عَلَيْكَ.')))
        self.assertIn(n('بِصِيغَةِ «أَنْشَدَ»'),b['usage_note_ar'])
