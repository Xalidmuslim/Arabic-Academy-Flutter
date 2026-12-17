import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def row(f,i):
    a=json.loads((D/f).read_text())
    return next(x for x in (a['entries'] if isinstance(a,dict) else a) if x['id']==i)
def n(s): return u.normalize('NFC',s)
class Print348LeftTail(unittest.TestCase):
    def test_success_and_effectiveness_are_separate(self):
        a=row('entries_bayna_textbook_v3u12_20261210.json','bayna_textbook_v3u12_057')
        b=row('entries_bayna_print348_left_tail_20261217.json','bayna_print348_left_tail_20261217_1585')
        self.assertIn(n('رَاسِبٌ'),a['antonyms'][1])
        self.assertEqual(b['arabic'],n('نَاجِعٌ'))
        self.assertNotIn(n('رَاسِبٌ'),' '.join(b['antonyms']))
        self.assertEqual(b['examples_ar'][0],n('وَضَعَ حَلًّا نَاجِعًا لِلْمُشْكِلَةِ.'))
    def test_existing_nahiya_and_nadi_keep_ids_and_source_borders(self):
        a=row('entries_bayna_textbook_v2u03_20261210.json','bayna_textbook_v2u03_065')
        self.assertEqual(a['source_provenance']['print_segment'],'tail')
        self.assertIn(n('هَبَّتِ الرِّيحُ مِنْ نَاحِيَةِ الشَّرْقِ.'),a['examples_ar'])
        b=row('entries.json','l2u02_023')
        self.assertEqual(b['source_provenance']['continued_on_printed_page'],349)
        self.assertEqual(b['source_provenance']['quran_reference'],'96:17')
        self.assertEqual(b['examples_ar'][3],n('فَلْيَدْعُ نَادِيَهُ'))
        self.assertIn(n('يَذْهَبُ صَدِيقِي إِلَى النَّادِي.'),b['examples_ar'])
