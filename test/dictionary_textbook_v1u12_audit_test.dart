import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Hobbies index distinguishes forms and preserves original identities',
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
      final unit = filterWordsByChapter(words, 1, 12);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 12 &&
          ref['part'] == 2 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(39, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in const [
        ('bayna_scan_v1_070', 1, 30, 108),
        ('l1u12_024', 2, 24, 108),
        ('bayna_textbook_v1u12_003', 3, 31, 104),
        ('bayna_textbook_v1u12_004', 4, 32, 109),
        ('bayna_print38_20261206_002', 5, 33, 108),
        ('bayna_textbook_v1u12_006', 6, 34, 106),
        ('bayna_textbook_v1u12_007', 7, 35, 106),
        ('bayna_textbook_v1u12_008', 8, 36, 106),
        ('bayna_textbook_v1u12_009', 9, 37, 106),
        ('l1u12_007', 10, 7, 106),
        ('bayna_textbook_v1u12_011', 11, 38, 106),
        ('bayna_textbook_v1u12_012', 12, 39, 106),
        ('bayna_textbook_v1u12_013', 13, 40, 106),
        ('editorial_textiles_20261025_021', 14, 41, 108),
        ('bayna_textbook_v1u12_015', 15, 44, 104),
        ('l1u12_003', 16, 3, 104),
        ('l2u02_018', 17, 42, 106),
        ('bayna_textbook_v1u12_018', 18, 45, 104),
        ('l2u09_017', 19, 43, 106),
        ('bayna_textbook_v1u12_020', 20, 46, 106),
        ('l1u12_008', 21, 8, 106),
        ('bayna_textbook_v1u12_022', 22, 47, 108),
        ('bayna_textbook_v1u12_023', 23, 48, 106),
        ('bayna_textbook_v1u12_024', 24, 49, 106),
        ('bayna_textbook_v1u12_025', 25, 50, 104),
        ('bayna_textbook_v1u12_026', 26, 51, 106),
        ('l1u12_002', 27, 2, 104),
        ('demo25', 28, 52, 111),
        ('bayna_textbook_v1u12_029', 29, 53, 104),
        ('bayna_textbook_v1u12_030', 30, 54, 104),
        ('bayna_textbook_v1u12_031', 31, 55, 105),
        ('bayna_textbook_v1u12_032', 32, 58, 106),
        ('bayna_textbook_v1u12_033', 33, 59, 106),
        ('demo10', 34, 56, 106),
        ('l1u12_005', 35, 5, 104),
        ('l1u12_004', 36, 4, 104),
        ('l1u12_006', 37, 6, 106),
        ('ind_adjective_cognition_20261025_097', 38, 57, 104),
        ('l1u12_001', 39, 1, 104),
      ]) {
        final word = unit.singleWhere((word) => word.id == id);
        final ref = word.bookReferences.singleWhere(
          (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
        );
        expect(ref['index'], ix);
        expect(ref['printed_glossary_page'], 475);
        expect(ref['pdf_glossary_page'], 259);
        expect(ref['printed_lesson_page'], pdf + 216);
        expect(ref['pdf_lesson_page'], pdf);
        if (pos == 1 || pos == 5) {
          expect(word.additionalMeanings, isNotEmpty);
        }
        if (pos == 10) {
          expect(word.meaning, contains('ائِرِ'));
          expect(word.additionalMeanings, anyElement(contains('مَعْرِضٍ')));
        }
        if (pos == 17 || pos == 19) {
          expect(word.bookReferences.any((ref) => ref['book'] == 2), isTrue);
        }
        if (pos == 23) {
          expect(word.arabic, 'طَوَابِعُ');
          expect(unit.any((item) => item.id == 'l1u12_008'), isTrue);
        }
        if (pos == 28) {
          expect(word.antonyms.single, 'طَوِيلٌ');
        }
        if (pos == 29) {
          expect(word.arabic, 'كُتُبٌ');
          expect(words.any((item) => item.arabic == 'كَتَبَ'), isTrue);
        }
        if (pos == 32) {
          expect(word.arabic, 'كُرَةُ الْقَدَمِ');
          expect(ref['printed_headword'], 'كُرَةُ قَدَمٍ');
        }
        if (pos == 34) {
          expect(
            word.bookReferences.map((ref) => ref['chapter']),
            containsAll([1, 7, 12]),
          );
        }
        if (pos == 4) {
          expect(word.arabic, 'أَهْوَى');
          expect(word.synonyms.single, contains('أُحِبُّ'));
        }
      }
    },
  );
}
