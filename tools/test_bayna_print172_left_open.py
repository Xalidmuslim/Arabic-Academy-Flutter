import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint172LeftOpenTest(unittest.TestCase):
    def test_exact_quote_bounds_and_old_id(self):
        f='entries_bayna_print172_left_open_20261214.json'
        a=get(f,'bayna_print172_20261214_006')
        b=get(f,'bayna_print172_20261214_007')
        self.assertEqual(a['source_provenance']['printed_plural'],normalize('NFC','سُكَّانٌ'))
        self.assertTrue(a['examples_ar'][1].endswith('سَاكِنًا'))
        self.assertEqual(b['source_provenance']['printed_verbal_nouns'],['سَيْلًا','سَيَلَانًا','سُيُولَةً'])
        self.assertEqual(b['examples_ar'][2],normalize('NFC','أَنْزَلَ مِنَ السَّمَاءِ مَاءً فَسَالَتْ أَوْدِيَةٌ بِقَدَرِهَا'))
        c=get('entries_bayna_textbook_v3u05_20261210.json','bayna_textbook_v3u05_019')
        self.assertIn(c['book_reference'],c['book_references'])
        self.assertEqual(c['source_provenance']['printed_plural'],'سَوَالِفُ')
