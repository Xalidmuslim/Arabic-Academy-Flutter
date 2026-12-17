import json
from pathlib import Path
import unittest
from unicodedata import normalize

DATA=Path(__file__).resolve().parents[1]/'assets/data'

def get(file, ident):
    return next(e for e in json.loads((DATA/file).read_text())['entries'] if e['id']==ident)

class Print365Left(unittest.TestCase):
    def test_book_explicitly_distinguishes_the_two_had_forms(self):
        file='entries_bayna_print365_left_20261217.json'
        a,b=json.loads((DATA/file).read_text())['entries']
        self.assertEqual([x['arabic'] for x in (a,b)], ['هَاجَ','هَادَ'])
        self.assertEqual([x['source_provenance']['quran_reference'] for x in (a,b)], ['39:21','7:156'])
        self.assertEqual(a['examples_ar'][1],normalize('NFC','ثُمَّ يَهِيجُ فَتَرَاهُ مُصْفَرًّا ثُمَّ يَجْعَلُهُ حُطَامًا'))
        c=get('entries_bayna_textbook_v4u14_20261212.json','bayna_textbook_v4u14_034')
        self.assertEqual(c['arabic'],'هَادٍ')
        self.assertTrue(c['book_references'])
        self.assertEqual(c['source_provenance']['quran_reference'],'13:7')

    def test_physical_attack_and_critical_review_are_both_attested(self):
        a=get('entries_bayna_textbook_v3u11_20261210.json','bayna_textbook_v3u11_056')
        self.assertEqual(a['examples_ar'][1],normalize('NFC','هَاجَمَ النُّقَّادُ دِيوَانَ الشَّاعِرِ الْجَدِيدِ.'))
        self.assertEqual(a['example_evidence'][:2],['printed_source_example']*2)
        self.assertTrue(a['book_references'])
    def test_both_immigration_identifiers_are_preserved(self):
        files=('entries_level3_05_06.json','entries_level3_03_04.json')
        for f,i in zip(files,('l3u06_029','l3u03_032')):
            a=get(f,i)
            self.assertEqual(a['source_provenance']['quran_reference'],'59:9')
            self.assertEqual(a['example_evidence'][1],'printed_quran_excerpt')
