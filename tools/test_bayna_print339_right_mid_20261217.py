import json
from pathlib import Path
import unicodedata as u
import unittest

D = Path(__file__).resolve().parents[1] / 'assets/data'
def norm(s): return u.normalize('NFC', s)
def read(file): return json.loads((D/file).read_text())['entries']
def get(f, key): return next(e for e in read(f) if e['id']==key)

class Print339RightMid(unittest.TestCase):
    def test_dispute_and_houses(self):
        a,b=read('entries_bayna_print339_right_mid_20261217.json')
        self.assertEqual((a['arabic'],b['arabic']),('مُنَازَعَةٌ','مَنَازِلُ'))
        self.assertEqual(a['example_evidence'],['printed_source_example']*2)
        self.assertEqual(b['source_provenance']['cross_reference'],'مَنْزِلٌ')

    def test_matching_and_event_ids_preserved(self):
        for f,key in [('entries_level3_05_06.json','l3u05_024'),('entries_daily_society_20261025.json','editorial_daily_society_20261025_012'),('entries_nouns_community_20261025.json','ind_noun_community_20261026_086'),('entries.json','l2u03_032')]:
            e=get(f,key)
            self.assertEqual(e['source_provenance']['printed_page'],339)
            self.assertEqual(e['example_evidence'],['printed_source_example']*2+['editorial_example_i3rab_reviewed'])
