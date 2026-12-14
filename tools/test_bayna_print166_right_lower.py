import json
from pathlib import Path
import unittest
from unicodedata import normalize

D=Path('assets/data')
def n(text):
    return normalize('NFC',text)

class BaynaPrint166RightLowerTest(unittest.TestCase):
    def test_leader_guarantor_and_claim_have_distinct_printed_evidence(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        name='entries_bayna_print166_right_lower_20261214.json'
        self.assertIn('assets/data/'+name,manifest['files'])
        claim=next(x for x in json.loads((D/'entries_bayna_textbook_v4u11_20261211.json').read_text())['entries']
                   if x['id']=='bayna_textbook_v4u11_025')
        rows=json.loads((D/name).read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows],['زَعَقَ','زُعَمَاءُ','زَعِيمٌ'])
        self.assertEqual(rows[1]['source_provenance']['cross_reference'],'زَعِيمٌ')
        self.assertEqual(rows[1]['example_evidence'],['editorial_example_i3rab_reviewed'])
        for row in [claim,*rows]:
            p=row['source_provenance']
            self.assertEqual((p['printed_page'],p['pdf_page'],p['print_column']),(166,170,'right'))
        for row,verse,quote in [(claim,'64:7','زَعَمَ الَّذِينَ كَفَرُوا أَنْ لَنْ يُبْعَثُوا'),
                               (rows[2],'68:40','سَلْهُمْ أَيُّهُمْ بِذَلِكَ زَعِيمٌ')]:
            self.assertEqual(row['source_provenance']['quran_reference'],verse)
            self.assertEqual(row['example_evidence'][1],'printed_quran_excerpt')
            self.assertEqual(row['examples_ar'][1],n(quote))
        self.assertIn('كَفِيلٌ',rows[2]['usage_note_ar'])
