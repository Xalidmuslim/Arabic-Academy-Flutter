"""Printed p. 226, left column: headword scope and Qur'an excerpt."""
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
    return next(r for r in data(f)['entries'] if r['id']==k)
class Print226LeftTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print226_left_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(226,231,'left'))
        want=['عَانَى','عَاهَةٌ','عَبَّ','عِبْءٌ','عَبَاءَةٌ','عُبَابٌ','عِبَادَاتٌ','عَبِثَ']
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,want)))
        self.assertEqual([x['id'] for x in obj['entries']],[f'bayna_print226_20261215_{j}' for j in range(346,354)])
        p=row('entries_bayna_textbook_v4u12_20261212.json','bayna_textbook_v4u12_042')
        s=row('entries_bayna_textbook_v3u04_20261210.json','bayna_textbook_v3u04_031')
        w=row('entries_level2_11_12.json','l2u11_004')
        for r in (p,s,w):
            self.assertEqual(r['source_provenance']['print_column'],'left')
            self.assertEqual(r['source_provenance']['printed_page'],226)
        self.assertEqual(p['source_provenance']['quran_reference'],'48:10')
        self.assertEqual(p['examples_ar'][0],n('وَمَنْ أَوْفَى بِمَا عَاهَدَ عَلَيْهُ اللَّهَ فَسَيُؤْتِيهِ أَجْرًا عَظِيمًا'))
        self.assertEqual(p['example_evidence'][0],'printed_quran_excerpt')
        self.assertEqual(s['source_provenance']['cross_reference'],n('عَبْدٌ'))
        self.assertEqual(obj['entries'][6]['source_provenance']['cross_reference'],n('عِبَادَةٌ'))
        unchanged=row('entries_bayna_textbook_v3u10_20261210.json','bayna_textbook_v3u10_037')
        self.assertEqual(unchanged['arabic'],n('عَبَثٌ'))
