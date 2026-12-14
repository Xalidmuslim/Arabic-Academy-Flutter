import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(text):
    return normalize('NFC',text)

class BaynaPrint167LeftOpenTest(unittest.TestCase):
    def test_well_derived_quran_form_and_two_cross_references(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        name='entries_bayna_print167_left_open_20261214.json'
        self.assertIn('assets/data/'+name,manifest['files'])
        time=next(x for x in json.loads((D/'entries_nouns_time_planning_20261026.json').read_text())['entries']
                  if x['id']=='editorial_time_20261026_002')
        a,b,c=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['زَمْزَمُ','زَمَّلَ','زُمَلَاءُ'])))
        for row in (time,a,b,c):
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(167,171,'left'))
        self.assertEqual(time['source_provenance']['cross_reference'],'زَمَانٌ')
        self.assertEqual(c['source_provenance']['cross_reference'],'زَمِيلٌ')
        self.assertEqual(a['examples_ar'][0],n('يَشْرَبُ الْحُجَّاجُ مِنْ مَاءِ زَمْزَمَ كَثِيرًا.'))
        self.assertEqual(b['source_provenance']['printed_hadith_quote'],n('زَمِّلُونِي زَمِّلُونِي'))
        self.assertEqual(b['examples_ar'][2],n('يَا أَيُّهَا الْمُزَّمِّلُ'))
        self.assertIn(n('الْمُتَزَمِّلُ'),b['usage_note_ar'])
