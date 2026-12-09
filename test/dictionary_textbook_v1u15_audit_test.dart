import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Health index preserves anatomical words, numbers and contextual senses',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(words, 1, 15);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 15 &&
          ref['part'] == 2 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(51, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in const [
        ('l1u15_004', 1, 4, 194),
        ('bayna_scan_v1_180', 2, 39, 193),
        ('l1u15_029', 3, 29, 188),
        ('bayna_print43_20261207_008', 4, 40, 190),
        ('l2u01_033', 5, 41, 189),
        ('bayna_scan_v1_288', 6, 42, 192),
        ('l1u15_025', 7, 25, 188),
        ('bayna_scan_20261114_004', 8, 43, 193),
        ('l1u15_002', 9, 2, 186),
        ('l1u15_003', 10, 3, 194),
        ('bayna_textbook_v1u15_011', 11, 44, 186),
        ('bayna_textbook_v1u15_012', 12, 45, 186),
        ('bayna_textbook_v1u15_013', 13, 46, 190),
        ('bayna_textbook_v1u15_014', 14, 47, 193),
        ('l1u15_024', 15, 24, 188),
        ('bayna_textbook_v1u15_016', 16, 48, 189),
        ('editorial_daily_food_20261025_061', 17, 49, 188),
        ('l1u15_005', 18, 5, 194),
        ('bayna_textbook_v1u15_019', 19, 50, 191),
        ('bayna_textbook_v1u15_020', 20, 51, 190),
        ('l1u15_008', 21, 8, 189),
        ('bayna_textbook_v1u15_022', 22, 52, 190),
        ('l2u02_003', 23, 53, 189),
        ('l1u15_016', 24, 16, 189),
        ('bayna_textbook_v1u15_025', 25, 54, 191),
        ('semantic_polysemy_20261025_030', 26, 55, 190),
        ('bayna_textbook_v1u15_027', 27, 56, 193),
        ('l1u15_020', 28, 20, 190),
        ('bayna_textbook_v1u15_029', 29, 57, 191),
        ('bayna_textbook_v1u15_030', 30, 58, 186),
        ('bayna_textbook_v1u15_031', 31, 59, 190),
        ('bayna_textbook_v1u15_032', 32, 60, 186),
        ('bayna_textbook_v1u15_033', 33, 61, 190),
        ('l1u15_017', 34, 17, 189),
        ('l1u15_011', 35, 11, 191),
        ('l1u15_014', 36, 14, 191),
        ('bayna_textbook_v1u15_037', 37, 62, 186),
        ('bayna_textbook_v1u15_038', 38, 63, 186),
        ('editorial_daily_society_20261025_056', 39, 64, 190),
        ('bayna_textbook_v1u15_040', 40, 65, 193),
        ('l1u15_033', 41, 33, 190),
        ('bayna_textbook_v1u15_042', 42, 66, 191),
        ('l1u15_030', 43, 30, 190),
        ('l1u15_034', 44, 34, 190),
        ('l1u15_012', 45, 12, 191),
        ('l1u15_013', 46, 13, 191),
        ('l3u02_024', 47, 67, 190),
        ('l1u15_006', 48, 6, 186),
        ('l1u15_015', 49, 15, 191),
        ('l1u15_032', 50, 32, 188),
        ('bayna_textbook_v1u15_051', 51, 68, 186),
      ]) {
        final word = unit.singleWhere((word) => word.id == id);
        final ref = word.bookReferences.singleWhere(
          (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
        );
        expect(ref['index'], ix);
        expect(ref['printed_glossary_page'], 476);
        expect(ref['pdf_glossary_page'], 260);
        expect(ref['printed_lesson_page'], pdf + 216);
        expect(ref['pdf_lesson_page'], pdf);
        if (pos == 5) {
          expect(word.additionalMeanings, anyElement(contains('سَيَّارَةُ الْإِسْعَافِ')));
          expect(word.bookReferences.any((ref) => ref['book'] == 2), isTrue);
        }
        if (pos == 7) {
          expect(ref['printed_headword'], 'أَصَابَ / يُصِيبُ');
          expect(word.additionalMeanings, anyElement(contains('أُصِيبَ بِالزُّكَامِ')));
        }
        if (pos == 11) {
          expect(word.arabic, 'الْبَاقِي');
        }
      }
    },
  );
}
