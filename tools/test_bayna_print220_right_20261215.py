"""Printed p. 220: seven precise lexicon headings, apart from illustration labels."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f): return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)

class Print220Test(unittest.TestCase):
    def test_scoped_word_forms_cross_references_and_nonsynonyms(self):
        chunk='entries_bayna_print220_right_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page']),(220,224))
        self.assertEqual([(x['arabic'],x['id']) for x in obj['entries']],[
            (n('طَيْرٌ'),'bayna_print220_20261215_298'),(n('طَيَّنَ'),'bayna_print220_20261215_299')])
        self.assertEqual(obj['entries'][0]['source_provenance']['cross_reference'],n('طَائِرٌ'))
        for f,k,target in [
            ('entries.json','l1u8_018','طَارَ'),
            ('entries_bayna_textbook_v4u13_20261212.json','bayna_textbook_v4u13_023','طُولٌ'),
            ('entries_bayna_textbook_v2u02_20261209.json','bayna_textbook_v2u02_033','طَائِرٌ'),
        ]:
            item=row(f,k)
            self.assertEqual(item['source_provenance']['cross_reference'],n(target))
            self.assertEqual((item['source_provenance']['printed_page'],item['source_provenance']['pdf_page']),(220,224))
        self.assertIn(n('الثَّدْيِيَّاتِ'),item['usage_note_ar'])
        self.assertIn('illustrations',str(item['source_provenance']))
        ghost=row('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_034')
        self.assertIn(n('تَحْلِيلِ الْإِشْعَاعِ'),n(ghost['meaning_ar']))
        self.assertIn(n('النَّائِمِ'),ghost['additional_meanings_ar'][0])
        mud=row('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_067')
        self.assertEqual(mud['source_provenance']['quran_reference'],['7:12','38:76'])
        self.assertEqual(mud['examples_ar'][1],n('قَالَ أَنَا خَيْرٌ مِنْهُ خَلَقْتَنِي مِنْ نَارٍ وَخَلَقْتَهُ مِنْ طِينٍ'))
