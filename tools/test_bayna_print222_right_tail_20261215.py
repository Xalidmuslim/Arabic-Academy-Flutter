"""Printed p. 222 lower: two distinct stems and a continuation across columns."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)
def data(f):return json.loads((D/f).read_text())
def row(f,k):return next(r for r in data(f)['entries'] if r['id']==k)
class Print222TailTest(unittest.TestCase):
    def test_scoped_wordforms_exact_passages_and_column_locations(self):
        chunk='entries_bayna_print222_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        noun,=data(chunk)['entries']
        self.assertEqual((noun['id'],noun['arabic']),('bayna_print222_20261215_313',n('ظَنٌّ')))
        self.assertEqual(noun['source_provenance']['cross_reference'],n('ظَنَّ'))
        verb=row('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_054')
        self.assertEqual(verb['source_provenance']['quran_reference'],['45:24','10:24','4:157'])
        self.assertEqual(verb['examples_ar'][:3],list(map(n,[
            'وَمَا لَهُمْ بِذَلِكَ مِنْ عِلْمٍ إِنْ هُمْ إِلَّا يَظُنُّونَ',
            'وَظَنَّ أَهْلُهَا أَنَّهُمْ قَادِرُونَ عَلَيْهَا',
            'مَا لَهُمْ بِهِ مِنْ عِلْمٍ إِلَّا اتِّبَاعَ الظَّنِّ'])))
        noon=row('entries.json','l1u6_022')
        self.assertEqual(noon['arabic'],n('ظُهْرٌ'))
        back=row('entries_semantic_disambiguation_20261025.json','semantic_polysemy_20261025_027')
        self.assertEqual(back['arabic'],n('ظَهْرٌ'))
        self.assertEqual(back['source_provenance']['print_column'],'left')
        show=row('entries_bayna_textbook_v2u01_20261209.json','bayna_textbook_v2u01_039')
        self.assertEqual(show['source_provenance']['example_continuation_column'],'left')
        self.assertEqual(show['examples_ar'][1],n('وَلَا تَقْرَبُوا الْفَوَاحِشَ مَا ظَهَرَ مِنْهَا وَمَا بَطَنَ'))
        display=row('entries_bayna_textbook_v3u05_20261210.json','bayna_textbook_v3u05_023')
        self.assertEqual(display['source_provenance']['cross_reference'],n('ظَاهِرَةٌ'))
        self.assertEqual(display['source_provenance']['pdf_page'],227)
