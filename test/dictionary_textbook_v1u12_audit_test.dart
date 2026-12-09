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
        unorderedEquals(List.generate(23, (i) => i + 1)),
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
        if (pos == 4) {
          expect(word.arabic, 'أَهْوَى');
          expect(word.synonyms.single, contains('أُحِبُّ'));
        }
      }
    },
  );
}
