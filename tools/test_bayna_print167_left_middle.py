import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(s): return normalize('NFC',s)
def rows(f): return json.loads((D/f).read_text())['entries']

class BaynaPrint167LeftMiddleTest(unittest.TestCase):
    def test_source_words_preserve_vocalization_and_existing_ids(self):
        name='entries_bayna_print167_left_middle_20261214.json'
        self.assertIn('assets/data/'+name,json.loads((D/'corpus_manifest.json').read_text())['files'])
        a,c=rows(name)
        self.assertEqual([a['arabic'],c['arabic']],list(map(n,['زَمْهَرِيرٌ','زِنْبِيلٌ'])))
        self.assertEqual(a['source_provenance']['quran_reference'],'76:13')
        self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt')
        self.assertEqual(c['source_provenance']['printed_plural'],'زَنَابِيلُ')
        self.assertIn(n('زَنْبِيلٌ'),c['usage_note_ar'])
        for f,i in [('entries.json','level1_topic1_027'),('entries_daily_society_20261025.json','editorial_daily_society_20261025_007')]:
            b=next(x for x in rows(f) if x['id']==i)
            self.assertEqual(b['source_provenance']['printed_plural'],n('زُمَلَاءُ'))
            self.assertEqual(b['examples_ar'][0],n('أَدْرُسُ مَعَ زُمَلَاءَ مِنْ شَتَّى بُلْدَانِ الْعَالَمِ.'))
            self.assertEqual((b['source_provenance']['printed_page'],b['source_provenance']['pdf_page']),(167,171))
