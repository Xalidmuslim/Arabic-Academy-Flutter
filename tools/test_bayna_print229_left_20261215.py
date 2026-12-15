"""Printed p. 229 left, including the final example that continues on p. 230."""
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
class Print229LeftTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print229_left_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(229,234,'left'))
        want=['عَدِمَ','عُدُولٌ','عَدِيدٌ','عَذَابٌ','عَذُبَ','عُذْرٌ','عَذَرَ']
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,want)))
        self.assertEqual(obj['entries'][1]['source_provenance']['cross_reference'],n('عَدَلَ'))
        j=obj['entries'][6]
        self.assertEqual(j['source_provenance']['print_continuation']['printed_page'],230)
        self.assertEqual(j['source_provenance']['quran_reference'],['9:94','7:164'])
        self.assertEqual(j['examples_ar'][2],n('قَالُوا مَعْذِرَةً إِلَى رَبِّكُمْ وَلَعَلَّهُمْ يَتَّقُونَ'))
        for f,k in [('entries_nouns_health_20261025.json','ind_noun_health_20261025_087'),('entries.json','l2u01_022'),('entries_level4_draft_05_06.json','l4draft05_003')]:
            x=row(f,k)
            self.assertEqual(x['source_provenance']['printed_page'],229)
            self.assertEqual(x['examples_ar'][0],n('لَا عَدْوَى وَلَا طِيَرَةَ'))
            self.assertEqual(x['example_evidence'][0],'printed_hadith_excerpt')
        self.assertEqual(row('entries_level3_13_14.json','l3u14_022')['source_provenance']['quran_reference'],'25:53')
        self.assertEqual(row('entries_level3_09_10.json','l3u10_029')['source_provenance']['quran_reference'],'9:26')
        self.assertEqual(row('entries_bayna_textbook_v3u13_20261210.json','bayna_textbook_v3u13_045')['source_provenance']['quran_reference'],'8:60')
        self.assertEqual(row('entries_bayna_textbook_v3u13_20261210.json','bayna_textbook_v3u13_044')['source_provenance']['quran_reference'],'5:2')
