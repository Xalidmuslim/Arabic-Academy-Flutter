import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print354RightBottom(unittest.TestCase):
    def test_new_heads_and_quran_attribution(self):
        r=rows('entries_bayna_print354_right_bottom_20261217.json')
        self.assertEqual([x['arabic'] for x in r],list(map(n,['نَذِيرٌ','نَزَحَ','نَزْرٌ'])))
        self.assertEqual(r[0]['source_provenance']['quran_references'],['25:51','25:56'])
        self.assertEqual(r[0]['example_evidence'][1:3],['printed_quran_full_verse']*2)
        self.assertIn(n('طَلَبًا لِلْعَمَلِ'),r[1]['examples_ar'][0])
        self.assertIn(n('كَثِيرٌ'),r[2]['antonyms'])
    def test_existing_vow_and_dispute_keep_ids_and_evidence(self):
        r=next(e for e in rows('entries_bayna_textbook_v4u11_20261211.json') if e['id']=='bayna_textbook_v4u11_045')
        self.assertEqual(r['examples_ar'][2],n('إِنِّي نَذَرْتُ لِلرَّحْمَنِ صَوْمًا'))
        self.assertEqual(r['example_evidence'][2],'printed_quran_excerpt')
        self.assertTrue(r['book_references'])
        for f,k in [('entries_editorial_enrichment_l4.json','lexical_enrichment_034'),('entries_level3_11_12.json','l3u12_002'),('entries_nouns_community_20261025.json','ind_noun_community_20261026_098'),('entries_level4_draft_15_16.json','l4u16_023')]:
            e=next(x for x in rows(f) if x['id']==k)
            self.assertEqual(e['source_provenance']['cross_reference'],n('نَازَعَ'))
            self.assertEqual(e['example_evidence'],['editorial_example_i3rab_reviewed'])
