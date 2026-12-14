import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint170LeftOpenTest(unittest.TestCase):
    def test_sair_has_two_roots_and_saigh_keeps_boundary(self):
        a=get('entries_bayna_textbook_v4u03_20261211.json','bayna_textbook_v4u03_032')
        self.assertIn(a['book_reference'],a['book_references'])
        self.assertEqual(a['source_provenance']['analysed_roots'],['س ي ر','س أ ر'])
        self.assertIn(normalize('NFC','جَاءَ مُحَمَّدٌ سَائِرًا مِنْ بَيْتِهِ إِلَى الْمَدْرَسَةِ.'),a['examples_ar'])
        q=get('entries_bayna_textbook_v3u14_20261207.json','bayna_textbook_v3u14_045')
        self.assertIn(q['book_reference'],q['book_references'])
        self.assertEqual(q['source_provenance']['quran_reference'],'16:66 (excerpt)')
        self.assertEqual(q['example_evidence'][0],'printed_quran_excerpt')
        self.assertTrue(q['examples_ar'][0].startswith('نُسْقِيكُمْ'))
        self.assertTrue(q['examples_ar'][0].endswith(normalize('NFC','سَائِغًا لِلشَّارِبِينَ')))
    def test_driver_homographs_and_example_continuation(self):
        for f,i in [('entries.json','l2u04_022'),('entries_nouns_transport_20261025.json','ind_noun_transport_20261026_007')]:
            e=get(f,i)
            self.assertEqual(e['source_provenance']['print_column'],'left')
            self.assertIn(normalize('NFC','سُوَّاقٌ'),e['grammar'][0])
        f='entries_bayna_print170_left_close_20261214.json'
        a=get(f,'bayna_print170_20261214_011')
        self.assertEqual(a['source_provenance']['analysed_roots_by_printed_sense'],{'1':'س أ ل','2':'س ي ل'})
        self.assertEqual(a['example_evidence'][0],'printed_quran_excerpt')
        self.assertEqual(a['source_provenance']['quran_reference'],'70:1')
        s=get(f,'bayna_print170_20261214_013')
        self.assertEqual(s['source_provenance']['printed_example_continuation_page'],171)
        self.assertIn(normalize('NFC','وَلَا تَحْتَاجُ إِلَى مَنْ يَعْلِفُهَا'),s['examples_ar'][0])
