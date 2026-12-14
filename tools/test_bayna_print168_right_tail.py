import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
class BaynaPrint168RightTailTest(unittest.TestCase):
    def test_exact_verse_two_cross_refs_and_reptile_scope(self):
        name='entries_bayna_print168_right_tail_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,d,e=json.loads((D/name).read_text())['entries']
        c=next(x for x in json.loads((D/'entries_bayna_textbook_v4u10_20261211.json').read_text())['entries'] if x['id']=='bayna_textbook_v4u10_020')
        self.assertEqual(c['book_references'][0]['pdf_lesson_page'],43)
        self.assertIn(n('قَصَّ الْخَيَّاطُ زَوَائِدَ الْقُمَاشِ بَعْدَ الْخِيَاطَةِ.'),c['examples_ar'])
        self.assertEqual([x['arabic'] for x in (a,c,d,e)],list(map(n,['زَهَقَ','زَوَائِدُ','زَوَابِعُ','زَوَاحِفُ'])))
        self.assertTrue(a['examples_ar'][0].startswith(n('وَقُلْ جَاءَ الْحَقُّ')))
        self.assertTrue(a['examples_ar'][0].endswith(n('كَانَ زَهُوقًا')))
        self.assertEqual(a['source_provenance']['quran_reference'],'17:81')
        self.assertEqual(c['source_provenance']['cross_reference'],n('زَائِدَةٌ'))
        self.assertEqual(d['source_provenance']['cross_reference'],n('زَوْبَعَةٌ'))
        self.assertIn(n('الْفَقَارِيَّةِ'),e['meaning_ar'])
        self.assertIn(n('لَا يَكْفِي الزَّحْفُ'),e['usage_note_ar'])
        b=next(x for x in json.loads((D/'entries_bayna_textbook_v3u11_20261210.json').read_text())['entries'] if x['id']=='bayna_textbook_v3u11_026')
        self.assertEqual(b['source_provenance']['cross_reference'],n('زَهَا'))
        self.assertTrue(b['book_references'])
        self.assertIn(n('بُسْرٌ'),b['meaning_ar'])
        for row in (a,b,c,d,e):
            v=row['source_provenance'];self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(168,172,'right'))
