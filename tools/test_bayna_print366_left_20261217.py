import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT=Path(__file__).resolve().parents[1]
def read(file):
    return json.loads((ROOT/'assets/data'/file).read_text())['entries']
def n(s):
    return normalize('NFC',s)

class Print366Left(unittest.TestCase):
    def test_new_headings_and_verse_bounds(self):
        rows=read('entries_bayna_print366_left_20261217.json')
        self.assertEqual([x['arabic'] for x in rows],list(map(n,('هَاوٍ','هَاوَدَ','هَبَاءٌ','هَبَطَ','هَبِلَ','هُبْلٌ','هَبُوبٌ','هَتَفَ','هَتَكَ'))))
        self.assertEqual(rows[2]['examples_ar'][1],n('فَجَعَلْنَاهُ هَبَاءً مَنْثُورًا'))
        self.assertEqual(rows[3]['examples_ar'][3],n('قِيلَ يَا نُوحُ اهْبِطْ بِسَلَامٍ مِنَّا'))
        self.assertEqual(rows[5]['source_provenance']['cross_reference'],'أَهْبَلُ')
        self.assertEqual(rows[-1]['source_provenance']['example_scan_printed_pages'],[366,367])
        self.assertTrue(rows[-1]['examples_ar'][1].endswith(n('بَيْنَهَا وَبَيْنَ اللَّهِ عَزَّ وَجَلَّ')))
    def test_preserved_habb_and_hubut_ids(self):
        row=next(x for x in read('entries_verbs_nature_20261025.json') if x['id']=='editorial_verbs_nature_20261025_050')
        self.assertEqual(row['source_provenance']['printed_page'],366)
        self.assertEqual(row['example_evidence'],['printed_source_example']*2+['editorial_example_i3rab_reviewed'])
        for fn,i in [('entries_daily_travel_20261025.json','editorial_daily_travel_20261025_015'),
                     ('entries_nouns_transport_20261025.json','ind_noun_transport_20261026_105'),
                     ('entries_advanced_astronomy_20261025.json','editorial_astronomy_20261025_052')]:
            row=next(x for x in read(fn) if x['id']==i)
            self.assertEqual(row['source_provenance']['cross_reference'],'هَبَطَ')
            self.assertEqual(row['example_evidence'],['editorial_example_i3rab_reviewed'])
