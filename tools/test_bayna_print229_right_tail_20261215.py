"""Printed p. 229: keep the two senses and three existing noun aliases."""
import json
import unicodedata
import unittest
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'assets'/'data'
def n(x):
    return unicodedata.normalize("NFC",x)
def data(f):
    return json.loads((D/f).read_text())
def row(f,k):
    return next(x for x in data(f)['entries'] if x['id']==k)
class Print229TailTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print229_right_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(229,234,'right'))
        x,=obj['entries']
        self.assertEqual(x['arabic'],n('عَدَّلَ'))
        j=row('entries_bayna_textbook_v3u13_20261210.json','bayna_textbook_v3u13_043')
        self.assertEqual(j['source_provenance']['quran_reference'],['5:8','4:58'])
        self.assertEqual(j['examples_ar'][1],n('وَلَا يَجْرِمَنَّكُمْ شَنَآنُ قَوْمٍ عَلَى أَلَّا تَعْدِلُوا اعْدِلُوا هُوَ أَقْرَبُ لِلتَّقْوَى'))
        self.assertEqual(j['examples_ar'][2],n('إِنَّ اللَّهَ يَأْمُرُكُمْ أَنْ تُؤَدُّوا الْأَمَانَاتِ إِلَى أَهْلِهَا وَإِذَا حَكَمْتُمْ بَيْنَ النَّاسِ أَنْ تَحْكُمُوا بِالْعَدْلِ'))
        for f,k in [('entries_nouns_community_20261025.json','ind_noun_community_20261026_101'),('entries_level3_09_10.json','l3u09_002'),('entries_daily_society_20261025.json','editorial_daily_society_20261025_079')]:
            self.assertEqual(row(f,k)['source_provenance']['cross_reference'],n('عَدَلَ'))
        self.assertEqual(row('entries_bayna_textbook_v3u03_20261210.json','bayna_textbook_v3u03_029')['source_provenance']['printed_page'],229)
