import json, re, unittest, unicodedata as u
from pathlib import Path
D=Path('assets/data')
n=lambda s:u.normalize('NFC',s)
class WorkCardsEighteenToTwentyNine(unittest.TestCase):
    def setUp(self):
        self.rows={x['id']:x for x in json.loads((D/'entries.json').read_text())['entries']}
    def test_six_index_cards(self):
        for pos,i,pdf,lesson in [(18,'l1u4_006',242,212),(23,'l1u8_009',316,216),(26,'l1u8_002',320,212),(27,'l1u8_013',341,214),(28,'l1u8_008',347,216),(29,'l1u8_015',374,214)]:
            x=self.rows[i]
            self.assertEqual(next(r for r in x['book_references'] if r.get('chapter')==8 and r.get('book')==1 and r.get('printed_glossary_position')==pos)['pdf_lesson_page'],lesson)
            self.assertIn(f'https://archive.org/download/12383/12383.pdf#page={pdf}',x['sources'])
            self.assertEqual(len(x['examples_ar']),len(x['example_evidence']))
            for k in ('meaning_ar','additional_meanings_ar','usage_note_ar','grammar','examples_ar','synonyms','antonyms'):
                val=x[k]; val=[val] if isinstance(val,str) else val
                for s in val:
                    self.assertEqual(s,n(s)); self.assertIsNone(re.search(r'[А-Яа-яЁё]',s))
    def test_distinct_senses(self):
        for i,count in [('l1u4_006',3),('l1u8_009',3),('l1u8_002',0),('l1u8_013',0),('l1u8_008',1),('l1u8_015',2)]:
            self.assertEqual(len(self.rows[i]['additional_meanings_ar']),count)
        self.assertIn(n('مُسْتَشْفَيَانِ'),' '.join(self.rows['l1u8_002']['grammar']))
    def test_existing_aliases_keep_scope_and_distinct_senses(self):
        for file,i,main in [
            ('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_016','l1u4_006'),
            ('entries_nouns_education_20261025.json','ind_noun_education_20261025_003','l1u8_009'),
            ('entries_daily_education_20261025.json','editorial_daily_education_20261025_060','l1u8_009'),
            ('entries_level4_draft_13_14.json','l4u14_024','l1u8_009'),
            ('entries_level4_draft_05_06.json','l4draft05_024','l1u8_002'),
            ('entries_nouns_health_20261025.json','ind_noun_health_20261025_009','l1u8_013'),
            ('entries_daily_society_20261025.json','editorial_daily_society_20261025_028','l1u8_008'),
            ('entries_nouns_community_20261025.json','ind_noun_community_20261026_042','l1u8_008')]:
            x=next(e for e in json.loads((D/file).read_text())['entries'] if e['id']==i)
            for k in ('meaning_ar','additional_meanings_ar','grammar','synonyms','antonyms'):
                self.assertEqual(x[k],self.rows[main][k],(i,k))
            self.assertEqual(len(x['examples_ar']),len(x['example_evidence']))
            self.assertFalse(any(r.get('book')==1 and r.get('chapter')==8 for r in x.get('book_references',[])))
            if i=='semantic_polysemy_20261025_016':
                self.assertEqual(x['sources'],['https://www.arabicacademy.gov.eg/ar/search_engine/roots/عمل'])
                self.assertNotIn('source_provenance',x)
