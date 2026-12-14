import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(text):
    return normalize('NFC',text)

class BaynaPrint167RightMiddleTest(unittest.TestCase):
    def test_derived_quran_form_and_two_slip_patterns(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        name='entries_bayna_print167_right_middle_20261214.json'
        self.assertIn('assets/data/'+name,manifest['files'])
        a,b,c=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c)],['زَلَفَ','زُلْفَى','زَلَقَ'])
        for row in (a,b,c):
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(167,171,'right'))
            self.assertEqual(row['book_references'],[])
        self.assertEqual(a['examples_ar'][0],n('وَأُزْلِفَتِ الْجَنَّةُ لِلْمُتَّقِينَ'))
        self.assertEqual(b['examples_ar'][0],n('وَمَا أَمْوَالُكُمْ وَلَا أَوْلَادُكُمْ بِالَّتِي تُقَرِّبُكُمْ عِنْدَنَا زُلْفَى'))
        self.assertEqual(a['example_evidence'][0],'printed_quran_excerpt')
        self.assertEqual(b['example_evidence'][0],'printed_quran_excerpt')
        self.assertIn(n('مِنْ «أَزْلَفَ»'),a['usage_note_ar'])
        self.assertIn(n('زَلِقَ يَزْلَقُ زَلَقًا'),c['grammar'][0])
        self.assertEqual(c['source_provenance']['printed_present'],'يَزْلُقُ')
