import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print347RightTop(unittest.TestCase):
    def test_heads_and_distinct_plural_attestation(self):
        r=rows('entries_bayna_print347_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in r],[n('مِيثَاقٌ'),n('مِيزَابٌ')])
        self.assertIn(n('مَوَاثِيقُ'),r[0]['grammar'][0])
        self.assertEqual(r[0]['source_provenance']['quran_reference'],'2:83')
        self.assertTrue(r[0]['examples_ar'][1].endswith(n('وَبِالْوَالِدَيْنِ إِحْسَانًا')))
    def test_existing_ids_and_distinct_senses(self):
        for f,i in [('entries.json','l2u04_030'),('entries_bayna_textbook_v3u03_20261210.json','bayna_textbook_v3u03_043'),('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_067')]:
            x=next(x for x in rows(f) if x['id']==i)
            self.assertEqual((x['source_provenance']['printed_page'],x['visual_verification']['pdf_page']),(347,350))
        m=next(x for x in rows('entries_bayna_textbook_v3u03_20261210.json') if x['id']=='bayna_textbook_v3u03_043')
        self.assertEqual(m['source_provenance']['quran_references'],['3:180','57:10'])
        self.assertEqual(m['examples_ar'][2],n('وَلِلَّهِ مِيرَاثُ السَّمَاوَاتِ وَالْأَرْضِ'))
