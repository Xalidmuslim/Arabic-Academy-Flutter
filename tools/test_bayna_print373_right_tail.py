import json
import unittest
from pathlib import Path
from unicodedata import normalize
D=Path(__file__).resolve().parents[1]/'assets/data'
def n(s): return normalize('NFC',s)
def get(f, id): return next(x for x in json.loads((D/f).read_bytes())['entries'] if x['id']==id)

class Print373RightTail(unittest.TestCase):
    def test_scan_provenance_and_preserved_cards(self):
        spec=[('entries.json','l2u03_022','وَاجِبٌ'),
              ('entries_level2_11_12.json','l2u12_030','وَاجَهَ'),
              ('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_065','وَاحَةٌ'),
              ('entries_bayna_textbook_v1u1_20261208.json','bayna_textbook_v1u1_044','وَاحِدٌ')]
        for f,id,h in spec:
            x=get(f,id)
            self.assertEqual(x['arabic'],n(h))
            p=x['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(373,376,'right'))
            self.assertEqual(len(x['examples_ar']),len(x['example_evidence']))
    def test_printed_senses_and_endings(self):
        duty=get('entries.json','l2u03_022')
        face=get('entries_level2_11_12.json','l2u12_030')
        oasis=get('entries_nouns_environment_20261025.json','ind_noun_environment_20261026_065')
        one=get('entries_bayna_textbook_v1u1_20261208.json','bayna_textbook_v1u1_044')
        self.assertEqual(duty['examples_ar'][0],n('لَكَ حُقُوقٌ، وَعَلَيْكَ وَاجِبَاتٌ.'))
        self.assertEqual(face['examples_ar'][:2],list(map(n,['وَاجَهَهُ بِابْتِسَامَةٍ طَيِّبَةٍ.','وَاجَهَ عَدُوَّهُ دُونَ خَوْفٍ.'])))
        self.assertEqual(oasis['examples_ar'][0],n('هَيَّا نَتَنَزَّهُ فِي تِلْكَ الْوَاحَةِ.'))
        self.assertEqual(one['examples_ar'][0],n('يَا صَاحِبَيِ السِّجْنِ أَأَرْبَابٌ مُتَفَرِّقُونَ خَيْرٌ أَمِ اللَّهُ الْوَاحِدُ الْقَهَّارُ'))
        self.assertEqual(one['example_evidence'][0],'printed_quran_excerpt')
        self.assertEqual(one['source_provenance']['quran_reference'],'12:39')
if __name__=='__main__': unittest.main()
