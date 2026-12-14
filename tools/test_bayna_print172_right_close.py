import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint172RightCloseTest(unittest.TestCase):
    def test_existing_ids_and_verbal_forms(self):
        for f,i,v in [('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_029','يُسَاعِدُ'),('entries.json','l1u5_029','يُسَافِرُ'),('entries_bayna_textbook_v3u10_20261210.json','bayna_textbook_v3u10_030','يَسُوقُ')]:
            e=get(f,i)
            self.assertEqual(e['source_provenance']['printed_present'],v)
            self.assertEqual(e['source_provenance']['printed_page'],172)
        d=get('entries_bayna_textbook_v3u10_20261210.json','bayna_textbook_v3u10_030')
        self.assertIn(d['book_reference'],d['book_references'])
        self.assertEqual(d['source_provenance']['quran_reference'],'19:86')
        self.assertEqual(d['examples_ar'][1],normalize('NFC','وَنَسُوقُ الْمُجْرِمِينَ إِلَى جَهَنَّمَ وِرْدًا'))
        self.assertEqual(d['example_evidence'][1],'printed_quran_excerpt')
