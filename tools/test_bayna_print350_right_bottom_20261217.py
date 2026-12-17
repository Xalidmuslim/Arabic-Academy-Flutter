import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,k):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==k)
def n(s): return u.normalize('NFC',s)
class Print350RightBottom(unittest.TestCase):
    def test_existing_fountain_and_camel(self):
        a,b=[row(f,k) for f,k in [('entries.json','l2u04_033'),('entries_bayna_textbook_v3u01_20261210.json','bayna_textbook_v3u01_037')]]
        self.assertEqual([x['source_provenance']['print_segment'] for x in (a,b)],['bottom','bottom'])
        self.assertIn(n('نَوَافِيرُ'),a['grammar'][0]); self.assertIn(n('نِيَاقٌ'),b['grammar'][0])
        self.assertEqual(b['source_provenance']['quran_reference'],'91:13')
        self.assertEqual(b['example_evidence'][2],'printed_quran_full_verse')
    def test_debate_not_same_as_accounting(self):
        c=row('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_025')
        self.assertTrue(any(n('اِسْتَقْصَى فِي حِسَابِ') in x for x in c['additional_meanings_ar']))
        self.assertEqual(c['examples_ar'][2],n('مَنْ نُوقِشَ الْحِسَابَ عُذِّبَ.'))
        self.assertEqual(c['example_evidence'][2],'printed_hadith_excerpt')
