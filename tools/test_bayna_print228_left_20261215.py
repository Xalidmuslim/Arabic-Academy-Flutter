"""Printed p. 228 left, including the second sense carried onto print p. 229."""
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
class Print228LeftTest(unittest.TestCase):
    def test_exact_print_and_existing_card_ids(self):
        chunk='entries_bayna_print228_left_20261215.json'
        self.assertIn(f'assets/data/{chunk}',data('corpus_manifest.json')['files'])
        obj=data(chunk)
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(228,233,'left'))
        self.assertEqual([x['arabic'] for x in obj['entries']],list(map(n,['عَجْوَةٌ','عُجُولٌ'])))
        self.assertEqual(obj['entries'][1]['source_provenance']['cross_reference'],n('عِجْلٌ'))
        a=row('entries_bayna_textbook_v4u02_20261211.json','bayna_textbook_v4u02_042')
        b=row('entries_level3_07_08.json','l3u08_016')
        c=row('entries_verbs_learning_20261025.json','editorial_verbs_learning_20261025_074')
        d=row('entries_bayna_textbook_v3u08_20261210.json','bayna_textbook_v3u08_041')
        e=row('entries_nouns_sports_recreation_20261026.json','editorial_sports_20261026_100')
        f=row('entries_bayna_textbook_v2u04_20261210.json','bayna_textbook_v2u04_035')
        for x in (a,b,c,d,e,f):
            self.assertEqual(x['source_provenance']['printed_page'],228)
        self.assertEqual(a['examples_ar'][0],n('أَأَلِدُ وَأَنَا عَجُوزٌ وَهَذَا بَعْلِي شَيْخًا'))
        self.assertEqual(b['source_provenance']['quran_reference'],'50:2')
        self.assertEqual(c['examples_ar'][1],n('لَقَدْ أَحْصَاهُمْ وَعَدَّهُمْ عَدًّا'))
        self.assertIn(n('الْكِسَائِيُّ'),d['usage_note_ar'])
        self.assertIn(n('عَدَّاؤُونَ'),e['grammar'][0])
        self.assertEqual(f['source_provenance']['print_continuation']['printed_page'],229)
        self.assertEqual(f['examples_ar'][:2],list(map(n,['إِنَّ عِدَّةَ الشُّهُورِ عِنْدَ اللَّهِ','فَمَا لَكُمْ عَلَيْهِنَّ مِنْ عِدَّةٍ تَعْتَدُّونَهَا'])))
