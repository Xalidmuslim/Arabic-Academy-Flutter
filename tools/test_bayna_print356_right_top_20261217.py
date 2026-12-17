import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print356RightTop(unittest.TestCase):
    def test_tissue_example_does_not_exclude_cardiac_muscle(self):
        a=next(e for e in rows('entries_nouns_health_20261025.json') if e['id']=='ind_noun_health_20261025_083')
        b=next(e for e in rows('entries_practical_textiles_20261025.json') if e['id']=='editorial_textiles_20261025_006')
        self.assertIn(n('نَسِيجُ الْقَلْبِ الْعَضَلِيُّ نَوْعٌ مِنَ النَّسِيجِ الْعَضَلِيِّ'),a['usage_note_ar'])
        self.assertEqual(a['examples_ar'][0],n('أَنْسِجَةُ الْعَضَلَاتِ تَخْتَلِفُ عَنْ أَنْسِجَةِ الْقَلْبِ.'))
        self.assertNotIn('source_provenance',b)
    def test_collective_and_causative_from_the_scan(self):
        a,b=rows('entries_bayna_print356_right_top_20261217.json')
        self.assertEqual([a['arabic'],b['arabic']],list(map(n,['نَشْءٌ','نَشَّأَ'])))
        self.assertEqual(a['source_provenance']['cross_reference'],n('نَاشِئٌ'))
        self.assertIn(n('تَنْشِئَةً إِسْلَامِيَّةً'),b['examples_ar'][0])
        self.assertIn(n('نُمُوَّ الطِّفْلِ'),b['usage_note_ar'])
