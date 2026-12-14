import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(text):
    return normalize('NFC',text)

class BaynaPrint166RightMiddleTest(unittest.TestCase):
    def test_existing_color_and_three_printed_examples(self):
        manifest=(D/'corpus_manifest.json').read_text()
        name='entries_bayna_print166_right_middle_20261214.json'
        self.assertIn(name,manifest)
        color=next(x for x in json.loads((D/'entries_bayna_textbook_v1u11_20261209.json').read_text())['entries']
                   if x['id']=='bayna_textbook_v1u11_020')
        self.assertEqual(color['source_provenance']['cross_reference'],'أَزْرَقُ')
        self.assertEqual(set(color['example_evidence']), {'editorial_example_i3rab_reviewed'})
        rows=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],['زُعَافٌ','زَعْزَعَ','زَعْفَرَانٌ'])
        self.assertEqual([x['examples_ar'][0] for x in rows],list(map(n,[
            'أَذَاقَهُ السُّمَّ الزُّعَافَ.','زَعْزَعَ صَوْتُ الرَّصَاصِ نُفُوسَ الْأَطْفَالِ.',
            'هَلْ وَضَعْتَ الزَّعْفَرَانَ فِي الْقَهْوَةِ؟'])))
        for row in rows:
            self.assertEqual(row['example_evidence'][0],'printed_source_example')
            self.assertEqual(row['book_references'],[])
        for row in [color,*rows]:
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(166,170,'right'))
        self.assertEqual(rows[1]['source_provenance']['printed_present'],'يُزَعْزِعُ')
