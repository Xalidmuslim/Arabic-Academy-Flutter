import json
from pathlib import Path
from unicodedata import normalize
import unittest
D=Path('assets/data')
def get(f,i):return next(e for e in json.loads((D/f).read_text())['entries'] if e['id']==i)
class BaynaPrint172RightOpenTest(unittest.TestCase):
    def test_defective_participle_and_two_verse_bounds(self):
        a=get('entries_bayna_print172_right_open_20261214.json','bayna_print172_20261214_001')
        self.assertEqual(a['arabic'],'سَاعٍ')
        self.assertEqual(a['source_provenance']['printed_plural'],'سُعَاةٌ')
        for f,i in [('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_011'),('entries_level3_07_08.json','l3u07_017'),('entries.json','l1u8_004'),('entries_nouns_time_planning_20261026.json','editorial_time_20261026_006')]:
            e=get(f,i)
            self.assertEqual(e['source_provenance']['printed_page'],172)
            self.assertEqual(e['source_provenance']['quran_reference'],'30:55 (excerpt); 16:77 (excerpt)')
            self.assertEqual(e['examples_ar'][2],normalize('NFC','مَا لَبِثُوا غَيْرَ سَاعَةٍ'))
            self.assertEqual(e['examples_ar'][3],normalize('NFC','وَمَا أَمْرُ السَّاعَةِ إِلَّا كَلَمْحِ الْبَصَرِ أَوْ هُوَ أَقْرَبُ'))
