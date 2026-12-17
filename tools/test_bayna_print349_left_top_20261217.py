import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print349LeftTop(unittest.TestCase):
    def test_new_heads_and_partial_quran_example(self):
        a,b,c=rows('entries_bayna_print349_left_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c)],[n('نَاسِكٌ'),n('نَاشَدَ'),n('نَاصِحٌ')])
        self.assertEqual(a['example_evidence'],['editorial_example_i3rab_reviewed'])
        self.assertIn(n('بِاتِّبَاعِ'),b['examples_ar'][1])
        self.assertEqual(c['source_provenance']['quran_reference'],'7:68')
        self.assertEqual(c['examples_ar'][1],n('وَأَنَا لَكُمْ نَاصِحٌ أَمِينٌ'))
        self.assertEqual(c['example_evidence'][1],'printed_quran_excerpt')
    def test_established_cards_preserve_old_examples(self):
        for f,i,ex in [
            ('entries_level3_01_02.json','l3u02_001','يَتَعَلَّمُ النَّاشِئُ أُمُورًا جَدِيدَةً.'),
            ('entries_level3_05_06.json','l3u05_009','أَصْدَرَ النَّاشِرُ كِتَابًا جَدِيدًا.'),
            ('entries_nouns_education_20261025.json','ind_noun_education_20261025_027','وَافَقَ النَّاشِرُ عَلَى طِبَاعَةِ الْكِتَابِ.')]:
            x=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(x['source_provenance']['printed_page'],349)
            self.assertIn(n(ex),x['examples_ar'])
