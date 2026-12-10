import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Level two professions index verifies positions and preserves IDs', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 6);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 2 &&
        ref['part'] == 1 &&
        ref['chapter'] == 6 &&
        ref['source_type'] == 'print_textbook_index_position';
    final refs = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      refs.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(65, (i) => i + 1)),
    );
    for (final (id, pos, ix, pdf) in [
      ('bayna_scan_v1_011', 1, 41, 161),
      ('bayna_print41_20261207_006', 2, 42, 161),
      ('l2u11_022', 3, 43, 153),
      ('l1u11_018', 4, 44, 153),
      ('bayna_textbook_v2u06_005', 5, 45, 153),
      ('bayna_scan_v1_347', 6, 46, 161),
      ('l2u04_047', 7, 47, 153),
      ('l2u12_029', 8, 48, 161),
      ('bayna_scan_v1_437', 9, 49, 161),
      ('bayna_print52_20261207_007', 10, 50, 157),
      ('bayna_print52_20261207_008', 11, 51, 157),
      ('bayna_scan_v1_512', 12, 52, 153),
      ('editorial_verbs_home_20261025_080', 13, 53, 161),
      ('bayna_print58_20261207_016', 14, 54, 161),
      ('bayna_textbook_v2u06_015', 15, 55, 157),
      ('ind_noun_community_20261026_038', 16, 56, 148),
      ('l2u05_036', 17, 57, 148),
      ('bayna_textbook_v2u06_018', 18, 58, 161),
      ('bayna_textbook_v2u06_019', 19, 59, 161),
      ('bayna_textbook_v2u06_020', 20, 60, 0),
      ('l2u10_028', 21, 61, 157),
      ('l2u11_016', 22, 62, 157),
      ('bayna_textbook_v2u06_023', 23, 63, 148),
      ('l2u11_015', 24, 64, 157),
      ('bayna_textbook_v2u06_025', 25, 65, 161),
      ('bayna_textbook_v2u06_026', 26, 66, 153),
      ('bayna_textbook_v2u06_027', 27, 67, 0),
      ('l2u14_039', 28, 68, 154),
      ('l2u06_023', 29, 69, 148),
      ('editorial_verbs_home_20261025_062', 30, 70, 161),
      ('l2u06_020', 31, 71, 157),
      ('l1u8_025', 32, 72, 153),
      ('editorial_verbs_social_20261025_052', 33, 73, 157),
      ('bayna_textbook_v2u06_034', 34, 74, 157),
      ('demo22', 35, 75, 157),
      ('ind_noun_commerce_20261026_075', 36, 76, 153),
      ('l2u05_019', 37, 77, 163),
      ('l1u3_022', 38, 78, 161),
      ('bayna_textbook_v2u06_039', 39, 79, 153),
      ('bayna_textbook_v2u06_040', 40, 80, 157),
      ('bayna_textbook_v2u06_041', 41, 81, 153),
      ('bayna_textbook_v2u06_042', 42, 82, 0),
      ('bayna_textbook_v2u06_043', 43, 83, 148),
      ('bayna_textbook_v2u06_044', 44, 84, 161),
      ('bayna_textbook_v2u06_045', 45, 85, 157),
      ('l3u08_015', 46, 86, 157),
      ('l2u12_011', 47, 87, 148),
      ('bayna_textbook_v2u06_048', 48, 88, 153),
      ('bayna_textbook_v2u06_049', 49, 89, 161),
      ('bayna_textbook_v2u06_050', 50, 90, 161),
      ('bayna_textbook_v1u11_032', 51, 91, 151),
      ('ind_adjective_character_20261025_050', 52, 92, 148),
      ('semantic_polysemy_20261025_034', 53, 93, 153),
      ('ind_adjective_material_20261025_104', 54, 94, 148),
      ('l3u07_018', 55, 95, 161),
      ('editorial_daily_society_20261025_020', 56, 96, 148),
      ('l4draft01_038', 57, 97, 161),
      ('l2u06_025', 58, 98, 148),
      ('bayna_textbook_v2u06_059', 59, 99, 148),
      ('bayna_textbook_v2u06_060', 60, 100, 161),
      ('bayna_textbook_v2u06_061', 61, 101, 153),
      ('l2u10_020', 62, 102, 153),
      ('bayna_textbook_v2u06_063', 63, 103, 161),
      ('l3u03_007', 64, 104, 157),
      ('l1u8_029', 65, 105, 153),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref['index'], ix);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['printed_lesson_page'], pdf == 0 ? isNull : pdf - 28);
      expect(ref['pdf_lesson_page'], pdf == 0 ? isNull : pdf);
    }
    expect(unit.length, 102);
    expect(
      refs.singleWhere(
        (ref) => ref['printed_glossary_position'] == 42,
      )['printed_headword'],
      'عَاطِلَةٌ',
    );
    expect(
      refs.singleWhere(
        (ref) => ref['printed_glossary_position'] == 42,
      )['pdf_lesson_page'],
      isNull,
    );
    expect(
      unit.singleWhere((word) => word.id == 'bayna_textbook_v2u06_048').arabic,
      'فِرْقَةٌ',
    );
    expect(
      refs.singleWhere(
        (ref) => ref['printed_glossary_position'] == 49,
      )['printed_headword'],
      'قَد\u064f\u0651وم', // NFC keeps the damma before the shadda.
    );

    expect(
      refs.singleWhere(
        (ref) => ref['printed_glossary_position'] == 34,
      )['printed_headword'],
      'سَالِمًا',
    );
    expect(
      unit.singleWhere((word) => word.id == 'bayna_textbook_v2u06_034').arabic,
      'سَالِمٌ',
    );
    expect(
      refs.singleWhere(
        (ref) => ref['printed_glossary_position'] == 35,
      )['printed_headword'],
      'سَهْلَة',
    );
    expect(unit.singleWhere((word) => word.id == 'demo22').arabic, 'سَهْلٌ');

    expect(
      refs.singleWhere(
        (ref) => ref['printed_glossary_position'] == 29,
      )['printed_headword'],
      'خِبْرَات',
    );
    expect(
      unit.singleWhere((word) => word.id == 'l2u06_023').arabic,
      'خِبْرَةٌ',
    );

    expect(
      refs.singleWhere(
        (ref) => ref['printed_glossary_position'] == 25,
      )['printed_headword'],
      'حِلْس (فِرَاش)',
    );
    expect(
      refs.singleWhere(
        (ref) => ref['printed_glossary_position'] == 27,
      )['printed_headword'],
      'خَالَطَ / يُخَالِطُ',
    );
    expect(unit.any((word) => word.arabic == 'أَصْلَحُ'), isFalse);
  });
}
