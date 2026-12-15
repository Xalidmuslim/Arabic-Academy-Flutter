"""Printed p. 217 left tail keeps shadda/vowels and contextual sense boundaries."""
import json
import unicodedata
import unittest
from pathlib import Path

D=Path(__file__).resolve().parents[1]/'assets'/'data'
n=lambda x: unicodedata.normalize('NFC',x)

def get(file,key):
    return next(row for row in json.loads((D/file).read_text())['entries'] if row['id']==key)

class Print217LeftTailTest(unittest.TestCase):
    def test_scoped_restored_ids_and_preserved_variants(self):
        chunk='entries_bayna_print217_left_tail_20261215.json'
        self.assertIn(f'assets/data/{chunk}',json.loads((D/'corpus_manifest.json').read_text())['files'])
        obj=json.loads((D/chunk).read_text())
        self.assertEqual((obj['printed_page'],obj['pdf_page'],obj['print_column']),(217,221,'left'))
        rows=obj['entries']
        self.assertEqual([(r['id'],r['arabic']) for r in rows],[
            (f'bayna_print217_20261215_{i}',n(h)) for i,h in enumerate(['طَلَّقَ','طَلَلٌ'],272)])
        self.assertEqual(rows[0]['source_provenance']['quran_reference'],'2:230')
        self.assertTrue(rows[0]['examples_ar'][0].endswith(n('زَوْجًا غَيْرَهُ﴾')))
        coated=get('entries_verbs_home_20261025.json','editorial_verbs_home_20261025_056')
        calm=get('entries_emotional_literacy_20261025.json','editorial_emotional_20261025_011')
        for row in (*rows,coated,calm):
            self.assertEqual(row['source_provenance']['print_segment'],'left_tail')
            self.assertEqual(len(row['examples_ar']),len(row['example_evidence']))
        self.assertIn(n('طَلْيًا وَطِلَاءً'),coated['grammar'][0])
        self.assertIn(n('قَلَقٌ'),calm['antonyms'])
