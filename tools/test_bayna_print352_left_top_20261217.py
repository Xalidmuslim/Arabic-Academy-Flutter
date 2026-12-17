import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print352LeftTop(unittest.TestCase):
    def test_three_new_heads_and_the_form_najuba(self):
        a,b,c=rows('entries_bayna_print352_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['نِجَارَةٌ','نَجَاسَةٌ','نَجُبَ'])))
        self.assertIn(n('يَنْجُبُ'),c['grammar'][0])
        self.assertIn(n('طَهَارَةٌ'),b['antonyms'][0])
    def test_three_stable_ids(self):
        for f,k in [('entries.json','l2u06_004'),('entries.json','l2u05_030'),('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_080')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['source_provenance']['print_column'],'left')
            self.assertEqual(e['source_provenance']['printed_page'],352)
