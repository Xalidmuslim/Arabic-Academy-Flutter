import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
class Print339LeftTail(unittest.TestCase):
    def test_three_restorations_and_printed_hadith_boundary(self):
        r=rows('entries_bayna_print339_left_tail_20261217.json')
        self.assertEqual([a['arabic'] for a in r],['مُنَاوَرَةٌ','مَنْبِتٌ','مِنْبَرٌ'])
        self.assertEqual(r[1]['source_provenance']['print_column'],'left')
        self.assertEqual(r[2]['examples_ar'][2],u.normalize('NFC','كَانَ إِذَا صَعِدَ الْمِنْبَرَ سَلَّمَ'))
        self.assertEqual(r[2]['source_provenance']['hadith_reference'],'سُنَنُ ابْنِ مَاجَهْ، ١١٠٩')
    def test_source_on_both_pages_stays_one_article(self):
        r=next(a for a in rows('entries_nouns_environment_20261025.json') if a['id']=='ind_noun_environment_20261026_150')
        p=r['source_provenance']
        self.assertEqual((p['printed_page'],p['continuation_printed_page'],p['continuation_pdf_page']), (339,340,343))
        self.assertEqual(r['examples_ar'][0],u.normalize('NFC','تُوجَدُ مَنَابِعُ النَّفْطِ فِي دُوَلِ الْخَلِيجِ.'))
        self.assertIn(u.normalize('NFC','بَحَثَ الرَّحَّالَةُ عَنْ مَنْبَعِ النَّهْرِ.'),r['examples_ar'])
