"""Protect the reviewed print page 215 tail and distinguish its witnesses."""
import json
import unicodedata
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / 'assets' / 'data'
n = lambda s: unicodedata.normalize('NFC', s)

def get(file, key):
    return next(row for row in json.loads((D / file).read_text())['entries'] if row['id'] == key)

class Print215LeftEndTest(unittest.TestCase):
    def test_scoped_verified_existing_ids_and_source_boundaries(self):
        for f, key, word, q, stop in [
            ('entries_adjectives_material_20261025.json','ind_adjective_material_20261025_084','طَرِيٌّ','16:14','تَلْبَسُونَهَا﴾'),
            ('entries.json','l2u04_024','طَرِيقٌ',None,'صَدَقَةٌ.'),
            ('entries_bayna_textbook_v4u12_20261212.json','bayna_textbook_v4u12_040','طَرِيقَةٌ','20:63; 72:11','قِدَدًا﴾'),
            ('entries_bayna_textbook_v1u5_20261209.json','bayna_textbook_v1u5_026','طَعَامٌ','88:6','ضَرِيعٍ﴾'),
        ]:
            row = get(f,key)
            self.assertEqual(row['arabic'], n(word))
            p = row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column'],p['print_segment']),
                             (215,219,'left','left_end'))
            self.assertEqual(p.get('quran_reference'),q)
            examples = [x for i,x in enumerate(row['examples_ar']) if row['example_evidence'][i]=='printed_source_example']
            self.assertTrue(examples[-1].endswith(n(stop)))
            if key=='l2u04_024':
                self.assertEqual(p['printed_hadith_status'],'meaning_preserved_exact_wording_distinguished')
                self.assertIn('https://sunnah.com/muslim:1009',row['sources'])
        legacy=get('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_029')
        self.assertEqual(legacy['arabic'],n('طَرِيقٌ'))
