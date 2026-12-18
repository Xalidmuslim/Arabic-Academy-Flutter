"""Printed p. 228 right: cross references, six restored articles and one open vocalization."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
def row(f,k):
    return next(x for x in data(f)['entries'] if x['id']==k)
class Print228RightTest(unittest.TestCase):
    def test_ajaf_separates_legacy_morphology_from_print(self):
        x=row('entries_bayna_print228_right_20261215.json','bayna_print228_20261215_372')
        self.assertIn(n('عَجُفَ يَعْجُفُ'),x['grammar'][0])
        self.assertIn(n('عَجِفَ يَعْجَفُ عَجَفًا'),x['grammar'][0])
        self.assertEqual(x['source_provenance']['printed_headword'],n('عَجَفَ'))
        self.assertEqual(x['visual_verification']['status'],'printed_vocalization_conflict_requires_review')
        self.assertIn('https://www.masaha.org/book/view/3706/page/221',x['sources'])
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print228_right_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(228,233,'right'))
        want=['عَجَبٌ','عَجَزَةٌ','عَجِفَ','عَجِلَ','عِجْلٌ','عَجَنَ']
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,want)))
        a,b,c,d,e,_=obj['entries']
        self.assertEqual(a['source_provenance']['cross_reference'],n('عَجِبَ'))
        self.assertEqual(b['source_provenance']['cross_reference'],n('عَاجِزٌ'))
        self.assertEqual(c['source_provenance']['printed_headword'],n('عَجَفَ'))
        self.assertEqual(c['visual_verification']['status'],'printed_vocalization_conflict_requires_review')
        self.assertEqual(c['examples_ar'][0],n('إِنِّي أَرَى سَبْعَ بَقَرَاتٍ سِمَانٍ يَأْكُلُهُنَّ سَبْعٌ عِجَافٌ'))
        self.assertEqual(d['examples_ar'][0],n('قَالَ هُمْ أُولَاءِ عَلَى أَثَرِي وَعَجِلْتُ إِلَيْكَ رَبِّ لِتَرْضَى'))
        self.assertEqual(e['examples_ar'][1],n('فَرَاغَ إِلَى أَهْلِهِ فَجَاءَ بِعِجْلٍ سَمِينٍ'))
        v=row('entries_bayna_textbook_v2u03_20261210.json','bayna_textbook_v2u03_043')
        self.assertIn(n('يَعْجِزُ'),v['grammar'][0])
        for file,key in [('entries_level4_draft_09_10.json','l4u10_006'),('entries_editorial_enrichment_l4.json','lexical_enrichment_008')]:
            x=row(file,key)
            self.assertEqual(x['source_provenance']['cross_reference'],n('عَجَزَ'))
            self.assertEqual(x['meaning_ar'],n('نَقْصٌ يَحْدُثُ عِنْدَمَا تَزِيدُ النَّفَقَاتُ عَلَى الْمَوَارِدِ.'))
            self.assertTrue(any(n('الْمِيزَانِيَّةِ') in y for y in x['additional_meanings_ar']))
        wheel=row('entries_nouns_transport_20261025.json','ind_noun_transport_20261026_055')
        self.assertTrue(any(n('التَّسَرُّعِ') in x for x in wheel['additional_meanings_ar']))
        self.assertIn(n('لِلسَّيَّارَةِ الصَّغِيرَةِ أَرْبَعُ عَجَلَاتٍ.'),wheel['examples_ar'])
