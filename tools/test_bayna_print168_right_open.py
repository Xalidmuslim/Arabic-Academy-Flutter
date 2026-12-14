import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint168RightOpenTest(unittest.TestCase):
    def test_verse_extents_and_date_lemma_keep_textbook_id(self):
        name='entries_bayna_print168_right_open_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,b=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b)],list(map(n,['زَنَى','زَنِيمٌ'])))
        self.assertEqual(a['source_provenance']['printed_verbal_nouns'],list(map(n,['زِنًا','زِنَاءٌ'])))
        self.assertEqual([(x['examples_ar'][0 if i==0 else 1],x['source_provenance']['quran_reference']) for i,x in enumerate((a,b))],[(n('وَلَا يَزْنُونَ'),'25:68'),(n('عُتُلٍّ بَعْدَ ذَلِكَ زَنِيمٍ'),'68:13')])
        row=next(x for x in json.loads((D/'entries_bayna_textbook_v3u11_20261210.json').read_text())['entries'] if x['id']=='bayna_textbook_v3u11_025')
        self.assertIn(n('تَلَوَّنَ الْبُسْرُ'),n(row['meaning_ar']))
        self.assertIn(n('زَهَا الْبُسْرُ عَلَى النَّخْلَةِ.'),row['examples_ar'])
        self.assertEqual(row['book_references'][0]['pdf_lesson_page'],63)
        self.assertTrue(row['source_provenance']['known_discrepancy'])
        for item in (a,b,row):
            v=item['source_provenance']
            self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(168,172,'right'))
