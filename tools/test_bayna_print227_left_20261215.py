"""Printed p. 227, left column: headword order, cross-references and exact quote boundaries."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
class Print227LeftTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        manifest=data('corpus_manifest.json')['files']
        def entries(part):
            name=f'entries_bayna_print227_left_{part}_20261215.json'
            self.assertIn(f'assets/data/{name}',manifest)
            obj=data(name)
            self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(227,232,'left'))
            return obj['entries']
        top=entries('top')
        tail=entries('tail')
        self.assertEqual([x['arabic'] for x in top],list(map(n,['عَبِيدٌ','عَتَادٌ','عَتَبَ','عَتَمَةٌ','عَتِيدٌ','عَتِيقٌ'])))
        self.assertEqual([x['arabic'] for x in tail],list(map(n,['عَثَا','عَجَائِزُ','عَجَاجٌ','عَجِبَ'])))
        self.assertEqual(top[0]['source_provenance']['cross_reference'],n('عَبْدٌ'))
        self.assertEqual(top[2]['source_provenance']['quran_reference'],'41:24')
        self.assertIn(n('يَسْتَعْتِبُوا'),top[2]['examples_ar'][1])
        self.assertEqual(top[4]['examples_ar'][0],n('مَا يَلْفِظُ مِنْ قَوْلٍ إِلَّا لَدَيْهِ رَقِيبٌ عَتِيدٌ'))
        self.assertEqual(top[5]['examples_ar'][1],n('وَلْيَطَّوَّفُوا بِالْبَيْتِ الْعَتِيقِ'))
        self.assertEqual(tail[0]['source_provenance']['quran_reference'],['2:60','7:74','11:85','26:183','29:36'])
        self.assertIn(n('عَثِيَ يَعْثَى'),tail[0]['usage_note_ar'])
        self.assertEqual(tail[3]['examples_ar'][0],n('وَإِنْ تَعْجَبْ فَعَجَبٌ قَوْلُهُمْ أَإِذَا كُنَّا تُرَابًا أَإِنَّا لَفِي خَلْقٍ جَدِيدٍ'))
        v=next(x for x in data('entries_verbs_home_20261025.json')['entries'] if x['id']=='editorial_verbs_home_20261025_075')
        f=next(x for x in data('entries_bayna_textbook_v4u03_20261211.json')['entries'] if x['id']=='bayna_textbook_v4u03_043')
        self.assertEqual(v['source_provenance']['printed_page'],227)
        self.assertEqual(f['source_provenance']['cross_reference'],n('عَثَرَ'))
