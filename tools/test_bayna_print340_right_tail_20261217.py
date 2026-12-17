import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print340RightTail(unittest.TestCase):
    def test_correct_vocalization_retains_id_and_examples(self):
        e=next(e for e in rows('entries_adjectives_context_20261025.json') if e['id']=='ind_adjective_context_20261025_183')
        self.assertEqual(e['arabic'],'مُنْتَشِرٌ')
        self.assertEqual(e['source_provenance']['print_segment'],'tail')
        self.assertEqual(e['examples_ar'][1],n('كَأَنَّهُمْ جَرَادٌ مُنْتَشِرٌ'))
        self.assertEqual(e['example_evidence'][1],'printed_quran_excerpt')
        self.assertIn(n('هَذَا النَّبَاتُ مُنْتَشِرٌ فِي الْمِنْطَقَةِ.'),e['examples_ar'])
    def test_product_plural_and_victor(self):
        prod,vict=rows('entries_bayna_print340_right_tail_20261217.json')
        self.assertEqual(prod['arabic'],'مُنْتَجَاتٌ')
        self.assertEqual(prod['source_provenance']['cross_reference'],'مُنْتَجٌ')
        self.assertEqual(vict['arabic'],'مُنْتَصِرٌ')
        self.assertIn('مُنْهَزِمٌ',vict['antonyms'])
        self.assertEqual(vict['examples_ar'][2],'أَمْ يَقُولُونَ نَحْنُ جَمِيعٌ مُنْتَصِرٌ')
        self.assertEqual(vict['example_evidence'][2],'printed_quran_full_verse')
