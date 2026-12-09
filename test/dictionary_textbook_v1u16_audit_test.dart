import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Vacation index preserves plural forms and previous chapter links',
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
      final unit = filterWordsByChapter(words, 1, 16);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 16 &&
          ref['part'] == 2 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(47, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in const [
        ('l3u13_002', 1, 22, 216),
        ('bayna_scan_v1_170', 2, 23, 214),
        ('bayna_textbook_v1u16_003', 3, 24, 212),
        ('l1u16_011', 4, 11, 212),
        ('bayna_scan_v1_451', 5, 25, 212),
        ('l1u16_016', 6, 16, 214),
        ('bayna_print35_20261206_004', 7, 26, 212),
        ('bayna_textbook_v1u16_008', 8, 27, 216),
        ('bayna_textbook_v1u16_009', 9, 28, 219),
        ('bayna_textbook_v1u16_010', 10, 29, 219),
        ('l1u10_001', 11, 30, 214),
        ('bayna_textbook_v1u16_012', 12, 31, 216),
        ('bayna_textbook_v1u16_013', 13, 32, 216),
        ('bayna_textbook_v1u16_014', 14, 33, 212),
        ('bayna_textbook_v1u16_015', 15, 34, 219),
        ('l1u3_034', 16, 35, 214),
        ('bayna_textbook_v1u16_017', 17, 36, 219),
        ('bayna_textbook_v1u16_018', 18, 37, 219),
        ('bayna_textbook_v1u16_019', 19, 38, 219),
        ('l1u12_027', 20, 39, 214),
        ('bayna_textbook_v1u16_021', 21, 40, 212),
        ('editorial_verbs_social_20261025_029', 22, 41, 216),
        ('l1u5_029', 23, 42, 214),
        ('l1u16_004', 24, 4, 212),
        ('bayna_textbook_v1u16_025', 25, 43, 219),
        ('l1u16_003', 26, 3, 212),
        ('bayna_textbook_v1u16_027', 27, 44, 219),
        ('bayna_textbook_v1u16_028', 28, 45, 212),
        ('l1u16_005', 29, 5, 216),
        ('bayna_textbook_v1u16_030', 30, 46, 216),
        ('bayna_textbook_v1u16_031', 31, 47, 216),
        ('bayna_textbook_v1u16_032', 32, 48, 212),
        ('bayna_textbook_v1u16_033', 33, 49, 212),
        ('l1u12_026', 34, 50, 214),
        ('bayna_textbook_v1u16_035', 35, 51, 212),
        ('l1u16_008', 36, 8, 216),
        ('bayna_textbook_v1u16_037', 37, 52, 213),
        ('level1_topic1_038', 38, 53, 0),
        ('bayna_textbook_v1u16_035', 39, 54, 230),
        ('bayna_textbook_v1u16_040', 40, 55, 216),
        ('bayna_textbook_v1u16_041', 41, 56, 219),
        ('l1u16_010', 42, 10, 216),
        ('bayna_textbook_v1u16_043', 43, 57, 216),
        ('bayna_textbook_v1u16_044', 44, 58, 216),
        ('bayna_textbook_v1u16_045', 45, 59, 214),
        ('l3u14_006', 46, 60, 215),
        ('bayna_textbook_v1u16_047', 47, 61, 212),
      ]) {
        final word = unit.singleWhere((word) => word.id == id);
        final ref = word.bookReferences.singleWhere(
          (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
        );
        expect(ref['index'], ix);
        expect(ref['printed_glossary_page'], 476);
        expect(ref['pdf_glossary_page'], 260);
        expect(ref['printed_lesson_page'], pdf == 0 ? isNull : pdf + 216);
        expect(ref['pdf_lesson_page'], pdf == 0 ? isNull : pdf);
        if (pos == 1) {
          expect(word.bookReferences.any((ref) => ref['book'] == 3), isTrue);
        }
        if (pos == 11) {
          expect(word.meaning, contains('الْحَرَارَةُ'));
          expect(word.additionalMeanings.any((meaning) => meaning.contains('ائِرَةِ')), isTrue);
          expect(word.bookReferences.any((ref) => ref['chapter'] == 10), isTrue);
        }
        if (pos == 12) {
          expect(unit.any((other) => other.id == 'l1u16_009'), isTrue);
          expect(word.id, isNot('l1u16_009'));
        }
        if (pos == 13) {
          expect(unit.any((other) => other.id == 'l1u14_001'), isTrue);
          expect(word.id, isNot('l1u14_001'));
        }
        if (pos == 16) {
          expect(word.bookReferences.any((ref) => ref['chapter'] == 3), isTrue);
        }
        if (pos == 20) {
          expect(word.antonyms.any((value) => value.startsWith('غَالٍ')), isTrue);
        }
        if (pos == 22) {
          expect(word.synonyms.contains('عَاوَنَ'), isTrue);
        }
        if (pos == 23) {
          expect(word.bookReferences.any((ref) => ref['chapter'] == 5), isTrue);
        }
        if (pos == 26) {
          expect(word.synonyms.first.startsWith('الص'), isTrue);
        }
        if (pos == 27) {
          expect(word.id, isNot('l1u10_006'));
        }
        if (pos == 32) {
          expect(unit.any((other) => other.id == 'l1u16_001'), isTrue);
        }
        if (pos == 35 || pos == 39) {
          expect(word.bookReferences.where(isIndex).map((r) => r['printed_glossary_position']), unorderedEquals([35, 39]));
        }
        if (pos == 37) {
          expect(unit.any((other) => other.id == 'l1u16_002'), isTrue);
        }
        if (pos == 40) {
          expect(unit.any((other) => other.id == 'l1u16_006'), isTrue);
        }
        if (pos == 44) {
          expect(word.arabic, 'مَكْتَبَاتٌ');
        }
        if (pos == 46) {
          expect(word.bookReferences.any((ref) => ref['book'] == 3 && ref['chapter'] == 14), isTrue);
        }
        if (pos == 8) {
          expect(word.arabic, 'جِبَالٌ');
          expect(unit.any((other) => other.id == 'l1u16_007'), isTrue);
        }
      }
    },
  );
}
