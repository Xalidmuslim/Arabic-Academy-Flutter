import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 13 keeps the original cards and printed order', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 13);
    final expected = [
      ('bayna_print41_20261207_008', 'احْتَقَرَ / تَحْتَقِرُ'),
      ('l2u16_019', 'اخْتِراعِ'),
      ('bayna_print44_20261207_001', 'ازْدِهارِ'),
      ('bayna_scan_v1_290', 'إسْهامَ'),
      ('bayna_scan_v1_292', 'أسْهَمَ'),
      ('bayna_scan_v1_367', 'أُصولِ'),
      ('ind_adjective_cognition_20261025_085', 'الأَصيلةِ'),
      ('ind_noun_commerce_20261026_024', 'إعْلانِ'),
      ('bayna_scan_v1_460', 'إعْمارِ'),
      ('editorial_astronomy_20261025_063', 'اكْتَشَفَ'),
      ('bayna_print33_20261206_002', 'آنَذاكَ'),
      ('bayna_print33_20261206_020', 'أَنْظارَ'),
      ('bayna_textbook_v4u13_013', 'بُروز'),
      ('ind_adjective_cognition_20261025_062', 'التَّجْرِيبِيَّةِ'),
      ('bayna_textbook_v4u13_015', 'تَسْخيرِ'),
      ('bayna_textbook_v4u13_016', 'تَعَرُّف'),
      ('bayna_textbook_v4u13_017', 'جَبْرِ'),
      ('bayna_textbook_v4u13_018', 'خِرَق'),
      ('bayna_textbook_v4u13_019', 'خِلافَة'),
      ('l1u10_006', 'صِفْرِ'),
      ('l2u04_038', 'ضَوْء'),
      ('bayna_textbook_v4u13_022', 'طَمَح / يَطْمَحُ'),
      ('bayna_textbook_v4u13_023', 'طِيلَة'),
      ('ind_adjective_cognition_20261025_056', 'عِلْمِيّ'),
      ('l2u01_001', 'عِنايَة'),
      ('bayna_textbook_v4u13_026', 'فائِقَة'),
      ('editorial_textiles_20261025_001', 'قُطْن'),
      ('editorial_textiles_20261025_004', 'كَتّان'),
      ('bayna_textbook_v4u13_029', 'كَشْف'),
      ('editorial_astronomy_20261025_043', 'كَوْن'),
      ('bayna_textbook_v4u13_031', 'كيمِياء'),
      ('bayna_textbook_v4u13_032', 'لَفَتَ / يَلْفِتُ'),
      ('bayna_textbook_v4u13_033', 'مُتَمَدِّن'),
      ('bayna_textbook_v4u13_034', 'مُجَرَّدَة'),
      ('ind_adjective_cognition_20261025_037', 'مَرْئِيّات'),
      ('ind_adjective_context_20261025_119', 'مُسْتَعْمَل'),
      ('l4draft07_033', 'مُصْطَلَحات'),
      ('ind_noun_environment_20261026_150', 'مَنابِع'),
      ('bayna_textbook_v4u13_039', 'نَظْرَة'),
      ('bayna_textbook_v4u13_040', 'وَرَق'),
    ];
    bool verified(Map<String, dynamic> ref) =>
        ref['source_type'] == 'print_textbook_index_position' &&
        ref['book'] == 4 &&
        ref['part'] == 2 &&
        ref['chapter'] == 13;
    final refs = unit.expand((word) => word.bookReferences).where(verified);
    expect(
      refs.map((r) => r['printed_glossary_position']),
      unorderedEquals(List.generate(expected.length, (i) => i + 1)),
    );
    for (var i = 0; i < expected.length; i++) {
      final (id, heading) = expected[i];
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(verified);
      expect(ref['printed_headword'], heading);
      expect(ref['index'], i + 26);
      expect(ref['printed_glossary_position'], i + 1);
      expect(ref['printed_glossary_page'], 435);
      expect(ref['pdf_glossary_page'], 219);
      final indexedOnly =
          id == 'ind_noun_commerce_20261026_024' ||
          id == 'bayna_textbook_v4u13_019';
      expect(ref['printed_lesson_page'], indexedOnly ? isNull : 333);
      expect(ref['pdf_lesson_page'], indexedOnly ? isNull : 117);
    }
  });
}
