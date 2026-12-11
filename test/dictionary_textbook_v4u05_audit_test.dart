import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 5 links all forty-four original positions', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 5);
    for (final (id, pos, exact, witness) in const [
      ('bayna_print40_20261207_005', 1, 'اتَّسَعَ', true),
      ('bayna_print42_20261207_003', 2, 'احْتَوى / تَحْتَوي', true),
      ('bayna_scan_v1_227', 3, 'أَرْوِقَةِ', true),
      ('bayna_textbook_v4u05_004', 4, 'الأَزْهَرُ', true),
      ('bayna_print14_restored_20261119_001', 5, 'أَشْبَهَ / يُشْبِهُ', true),
      ('bayna_scan_v1_516', 6, 'أَفْضَلُ', false),
      ('bayna_textbook_v4u05_007', 7, 'آلاف', true),
      ('l2u03_027', 8, 'الانْفِصالِ', true),
      ('bayna_textbook_v3u10_011', 9, 'الأَوقافِ', true),
      ('bayna_print38_20261206_005', 10, 'الأَيتامِ', true),
      ('l2u06_010', 11, 'التّاجِرِ', true),
      ('l1u2_032', 12, 'جامِعُ', true),
      ('bayna_textbook_v4u05_013', 13, 'جِهات', true),
      ('bayna_textbook_v4u05_014', 14, 'حاضِرِ', true),
      ('l3u01_011', 15, 'حِفْظِ', true),
      ('l4independent_20261025_b_008', 16, 'خُصِّصَ', true),
      ('bayna_textbook_v4u05_017', 17, 'خِيْرَة', true),
      ('bayna_textbook_v4u05_018', 18, 'داخِلِيّ', true),
      ('semantic_polysemy_20261025_065', 19, 'رِئاسَةِ', true),
      ('bayna_textbook_v4u05_020', 20, 'رُؤَساءُ', true),
      ('l2u06_022', 21, 'رِبْحِ', true),
      ('bayna_textbook_v4u05_022', 22, 'رَواتِب', true),
      ('editorial_architecture_20261026_008', 23, 'رُواقٌ', true),
      ('editorial_verbs_social_20261025_029', 24, 'ساعَدَ / تُساعِدُ', true),
      ('bayna_textbook_v4u05_025', 25, 'شَريعَة', true),
      ('bayna_textbook_v4u05_026', 26, 'شَهِدَ / يَشْهَدُ', true),
      ('bayna_textbook_v4u05_027', 27, 'شُهْرَةَ', true),
      ('l2u06_003', 28, 'صانِع', true),
      ('bayna_textbook_v4u05_029', 29, 'طائِفَة', true),
      ('bayna_textbook_v4u05_030', 30, 'طالَعَ / يُطالِعُ', true),
      ('bayna_textbook_v4u05_031', 31, 'طَلْق', true),
      ('bayna_textbook_v2u12_034', 32, 'عالِيَة', true),
      ('l2u11_035', 33, 'عَبَدَ / يَعْبُدُ', true),
      ('bayna_textbook_v4u05_034', 34, 'عَهِدَ / يَعْهَدُ', true),
      ('bayna_textbook_v4u05_035', 35, 'غَنِيّ', true),
      ('bayna_textbook_v4u05_036', 36, 'قِلَّة', true),
      ('bayna_textbook_v4u05_037', 37, 'كَثْرَةً', true),
      ('l2u16_026', 38, 'كَفاءَة', true),
      ('bayna_textbook_v1u16_035', 39, 'كُلٌّ', true),
      ('bayna_textbook_v4u05_040', 40, 'مِئات', true),
      ('bayna_textbook_v4u05_041', 41, 'مُتَعَدِّدَة', true),
      ('bayna_textbook_v4u05_042', 42, 'مَجّاناً', true),
      ('bayna_textbook_v4u05_043', 43, 'مَذْهَب', true),
      ('bayna_textbook_v4u05_044', 44, 'مَلاعِبَ', true),
    ]) {
      final card = unit.singleWhere((w) => w.id == id);
      final ref = card.bookReferences.singleWhere(
        (ref) =>
            ref['source_type'] == 'print_textbook_index_position' &&
            ref['book'] == 4 &&
            ref['part'] == 1 &&
            ref['chapter'] == 5 &&
            ref['printed_glossary_position'] == pos,
      );
      expect(ref['printed_headword'], exact);
      expect(ref['index'], 34 + pos);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 219);
      expect(ref['printed_lesson_page'], witness ? 101 : null);
      expect(ref['pdf_lesson_page'], witness ? 119 : null);
    }
    final sourceRefs = unit
        .expand((word) => word.bookReferences)
        .where(
          (ref) =>
              ref['source_type'] == 'print_textbook_index_position' &&
              ref['book'] == 4 &&
              ref['part'] == 1 &&
              ref['chapter'] == 5,
        );
    final positions = sourceRefs
        .map((ref) => ref['printed_glossary_position'])
        .toList();
    expect(positions, unorderedEquals(List.generate(44, (i) => i + 1)));
    expect(unit.length, 78);
    expect(
      unit.any((w) => w.id == 'bayna_scan_v1_312'),
      isFalse,
      reason: 'The comparative أَشْبَهُ is not the verbal pair',
    );
  });
}
