import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def n(s): return normalize('NFC',s)
def find(f,i):return next(x for x in json.loads((D/f).read_text())['entries'] if x['id']==i)
class BaynaPrint169RightOpenTest(unittest.TestCase):
    def test_existing_lesson_links_and_exact_verse_boundaries(self):
        name='entries_bayna_print169_right_open_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        c,=json.loads((D/name).read_text())['entries']
        a=find('entries.json','l2u03_002'); b=find('entries_bayna_textbook_v3u13_20261210.json','bayna_textbook_v3u13_036')
        self.assertEqual(len(a['book_references']),3)
        self.assertEqual(b['book_references'][0]['pdf_lesson_page'],108)
        self.assertEqual(a['examples_ar'][1],n('فِيهِمَا مِنْ كُلِّ فَاكِهَةٍ زَوْجَانِ'))
        self.assertIn(n('صِنْفَانِ'),a['usage_note_ar'])
        self.assertEqual(c['arabic'],n('زُورٌ'))
        self.assertEqual(c['examples_ar'][1],n('وَاجْتَنِبُوا قَوْلَ الزُّورِ'))
        self.assertEqual([x['source_provenance'].get('quran_reference') for x in (a,c)],['55:52','22:30'])
        for row in (a,b,c):
            v=row['source_provenance'];self.assertEqual((v['printed_page'],v['pdf_page'],v['print_column']),(169,173,'right'))
