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
        unorderedEquals(List.generate(24, (i) => i + 1)),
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
        if (pos == 8) {
          expect(word.arabic, 'جِبَالٌ');
          expect(unit.any((other) => other.id == 'l1u16_007'), isTrue);
        }
      }
    },
  );
}
