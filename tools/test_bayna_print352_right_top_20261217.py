import json
from pathlib import Path
import unicodedata as u
import unittest
D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f):return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)
class Print352RightTop(unittest.TestCase):
    def test_scoped_form_mismatch(self):
        a,b,c=rows('entries_bayna_print352_right_top_20261217.json')
        self.assertEqual([x['arabic'] for x in (a,b,c)],list(map(n,['نَتَائِجُ','نَتَجَ','نَتَفَ'])))
        self.assertEqual(b['source_provenance']['printed_mismatched_present'],n('يُنْتِجُ'))
        self.assertEqual(b['source_provenance']['evidence_scope'],'standalone_headword_only_mismatched_derivatives')
        for f,k in [('entries.json','l2u06_034'),('entries_verbs_social_20261025.json','editorial_verbs_social_20261025_086')]:
            e=next(x for x in rows(f) if x['id']==k)
            if k=='l2u06_034':
                self.assertEqual(e['source_provenance']['printed_page'],32)
                self.assertEqual(e['secondary_source_provenance'][0]['printed_headword'],n('نَتَجَ'))
                self.assertEqual(e['example_evidence'][-1],'printed_example_under_different_headword')
            else:
                self.assertEqual(e['source_provenance']['printed_headword'],n('نَتَجَ'))
                self.assertEqual(e['example_evidence'][0],'printed_example_under_different_headword')
    def test_printed_cross_references(self):
        a=rows('entries_bayna_print352_right_top_20261217.json')[0]
        self.assertEqual(a['source_provenance']['cross_reference'],n('نَتِيجَةٌ'))
        b=next(x for x in rows('entries_bayna_textbook_v4u10_20261211.json') if x['id']=='bayna_textbook_v4u10_042')
        self.assertEqual(b['source_provenance']['cross_reference'],n('نَتَفَ'))
