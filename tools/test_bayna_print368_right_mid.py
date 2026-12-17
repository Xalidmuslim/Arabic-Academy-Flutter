import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / 'assets/data'
def row(fn,key):
    return next(e for e in json.loads((D/fn).read_text())['entries'] if e['id']==key)

class Print368RightMid(unittest.TestCase):
    def test_three_similar_forms_keep_their_meanings_sources_and_original_ids(self):
        for fn,key,word,verse,pos in [
            ('entries_level3_01_02.json','l3u01_013','هُدًى','3:73',50),
            ('entries_bayna_textbook_v3u04_20261210.json','bayna_textbook_v3u04_046','هَدَى','93:7',46),
            ('entries.json','l1u14_012','هَدْيٌ','2:196',54),
        ]:
            e=row(fn,key); self.assertEqual(e['arabic'],word)
            self.assertEqual(e['source_provenance']['printed_page'],368)
            self.assertEqual(e['source_provenance']['quran_reference'],verse)
            self.assertTrue(any(x.get('printed_glossary_position')==pos for x in e['book_references']))
        other=row('entries_level3_03_04.json','l3u04_023')
        self.assertNotEqual(other.get('source_provenance',{}).get('printed_page'),368)

    def test_gift_example_is_not_mislabeled_as_a_verbatim_hadith(self):
        e=row('entries_bayna_textbook_v2u01_20261209.json','bayna_textbook_v2u01_066')
        self.assertIn(normalize('NFC','وَيَجْزِي عَلَيْهَا'),e['examples_ar'][0])
        self.assertEqual(e['example_evidence'][0],'printed_example_hadith_wording_differs')
        self.assertTrue(e['source_provenance']['hadith_parallel_wording_differs'])
        self.assertEqual(len(e['examples_ar']),4)
