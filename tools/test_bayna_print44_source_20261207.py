import json
from pathlib import Path
import unittest
import unicodedata as ud

class Print44(unittest.TestCase):
    def test_manifest_standalone_order_and_examples_evidence(self):
        p=Path('assets/data')
        f=p/'entries_bayna_print44_20261207.json'
        self.assertIn(str(f),json.loads((p/'corpus_manifest.json').read_text())['files'])
        new=json.loads(f.read_text())['entries'][:5]
        self.assertEqual([d['arabic'] for d in new], [ud.normalize('NFC',w) for w in ['اِزْدِهَارٌ','اِزْدَهَرَ','اِزْدِيَادٌ','اِسْتَأْثَرَ','اِسْتَأْذَنَ']])
        for e,n in zip(new,[0,2,0,1,2]):
            self.assertEqual((e['source_provenance']['printed_page'],e['source_provenance']['pdf_page']),(44,48))
            self.assertEqual(e['example_evidence'].count('printed_source_example'),n)
        self.assertEqual(new[0]['source_provenance']['cross_reference'],'ازْدَهَرَ')
        self.assertEqual(new[2]['source_provenance']['cross_reference'],'ازْدَادَ')
        self.assertEqual(new[4]['examples_ar'][-1],'﴿وَيَسْتَأْذِنُ فَرِيقٌ مِنْهُمْ﴾')

    def test_rental_and_hiring_both_existing_ids_and_examples(self):
        p=Path('assets/data')
        for f,k,phrase in [('entries.json','l1u3_030','شَقَّةً'),('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_067','سَيَّارَةً')]:
            row=next(e for e in json.loads((p/f).read_text())['entries'] if e['id']==k)
            self.assertEqual(row['source_provenance']['printed_page'],44)
            self.assertEqual(len(row['additional_meanings_ar']),1)
            self.assertEqual(row['example_evidence'],['printed_source_example','printed_source_example','editorial_example_i3rab_reviewed'])
            self.assertIn(ud.normalize('NFC',phrase),row['examples_ar'][-1])
