import json
import unicodedata
import unittest
from pathlib import Path
from validate_dictionary import load_corpus

D = Path(__file__).resolve().parents[1] / 'assets' / 'data'
F = 'entries_bayna_print324_left_top_20261217.json'

def n(s):
    return unicodedata.normalize("NFC",s)

class PrintedPage324LeftTop(unittest.TestCase):
    def test_scan_headwords_and_cross_references(self):
        manifest=json.loads((D/'corpus_manifest.json').read_text())
        self.assertIn('assets/data/'+F, manifest['files'])
        rows=json.loads((D/F).read_text())['entries']
        self.assertEqual([x['arabic'] for x in rows], list(map(n,['مُطَهِّرٌ','مَطِيرٌ','مُطِيعٌ','مَظَارِيفُ','مَظَاهِرُ','مُظَاهَرَةٌ','مَظْرُوفٌ'])))
        self.assertEqual([x['source_provenance']['cross_reference'] for x in rows[3:5]], ['مَظْرُوفٌ','مَظْهَرٌ'])
        self.assertTrue(all(x['example_evidence']==['editorial_example_i3rab_reviewed'] for x in rows[3:5]))
        self.assertEqual(rows[1]['examples_ar'][0], 'كَيْفَ تَخْرُجُ فِي هَذَا الْيَوْمِ الْمَطِيرِ؟')
        self.assertEqual(rows[2]['examples_ar'][0], 'هَذَا ابْنٌ مُطِيعٌ لِوَالِدَيْهِ.')

    def test_disinfectant_not_merged_with_passive_adjective(self):
        ids={n(x['arabic']):x['id'] for x in load_corpus()['entries']}
        self.assertEqual(ids[n('مُطَهِّرٌ')], 'bayna_print324_left_top_20261217_1331')
        self.assertEqual(ids[n('مُطَهَّرٌ')], 'ind_adjective_context_20261025_128')

    def test_umbrella_meanings_span_two_printed_pages(self):
        x=next(x for x in json.loads((D/'entries.json').read_text())['entries'] if x['id']=='l1u10_004')
        p=x['source_provenance']
        self.assertEqual((p['printed_page'],p['pdf_page'],p['example_continuation_printed_page'],p['example_continuation_pdf_page']), (324,327,325,328))
        self.assertEqual(x['examples_ar'][2], n('هَبَطَ الْمِظَلِّيُّ بِالْمِظَلَّةِ.'))
        self.assertEqual(x['example_evidence'], ['printed_source_example']*3+['editorial_example_i3rab_reviewed'])
        self.assertTrue(any('الطَّائِرَةِ' in n(m) or n('الطَّائِرَةِ') in n(m) for m in x['additional_meanings_ar']))
