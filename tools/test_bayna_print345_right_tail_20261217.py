import json
from pathlib import Path
import unicodedata as u
import unittest

D=Path(__file__).resolve().parents[1]/'assets/data'
def rows(f): return json.loads((D/f).read_text())['entries']
def n(s): return u.normalize('NFC',s)

class Print345RightTail(unittest.TestCase):
    def test_sent_and_sender_are_distinct(self):
        r,=rows('entries_bayna_print345_right_tail_20261217.json')
        self.assertEqual(r['arabic'],n('مُوَجَّهٌ'))
        self.assertIn(n('مُوَجِّهٌ'),r['usage_note_ar'])
        self.assertEqual(r['examples_ar'],[n('هَذِهِ رِسَالَةٌ مُوَجَّهَةٌ إِلَى وَالِدِي.')])

    def test_summary_and_attendance_keep_old_ids_and_print_scope(self):
        r=next(x for x in rows('entries_adjectives_cognition_20261025.json') if x['id']=='ind_adjective_cognition_20261025_014')
        self.assertIn(n('اسْتَمَعْتُ إِلَى مُوجَزِ الْأَنْبَاءِ.'),r['examples_ar'])
        self.assertEqual(r['source_provenance']['printed_image_caption_contrast'][1],n('مُطَوَّلٌ'))
        e=next(x for x in rows('entries_adjectives_context_20261025.json') if x['id']=='ind_adjective_context_20261025_044')
        self.assertTrue(e['book_references'])
        self.assertEqual(e['source_provenance']['unconfirmed_bottom_example_status'],'partly_clipped_in_control_scan_not_transcribed_as_verified')
        self.assertEqual(e['example_evidence'].count('printed_source_example'),1)
        self.assertTrue(any(x.startswith('غَائِبٌ') for x in e['antonyms']))
        self.assertTrue(any(x.startswith('مَعْدُومٌ') for x in e['antonyms']))
