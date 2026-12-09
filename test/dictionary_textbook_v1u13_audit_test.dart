import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Travel index distinguishes forms and preserves original identities',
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
      final unit = filterWordsByChapter(words, 1, 13);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 13 &&
          ref['part'] == 2 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(27, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in const [
        ('bayna_scan_v1_238', 1, 25, 134),
        ('l1u13_015', 2, 15, 134),
        ('bayna_textbook_v1u13_003', 3, 27, 134),
        ('l1u2_017', 4, 26, 132),
        ('bayna_textbook_v1u13_005', 5, 28, 132),
        ('bayna_textbook_v1u13_006', 6, 29, 132),
        ('bayna_textbook_v1u13_007', 7, 30, 132),
        ('bayna_textbook_v1u13_008', 8, 31, 132),
        ('l1u13_003', 9, 3, 132),
        ('bayna_textbook_v1u13_010', 10, 34, 139),
        ('l1u13_001', 11, 1, 132),
        ('l1u13_005', 12, 5, 136),
        ('bayna_textbook_v1u13_013', 13, 35, 132),
        ('bayna_textbook_v1u13_014', 14, 36, 132),
        ('l3u16_024', 15, 32, 134),
        ('bayna_textbook_v1u13_016', 16, 37, 139),
        ('bayna_textbook_v1u10_026', 17, 33, 139),
        ('l1u13_008', 18, 8, 134),
        ('bayna_textbook_v1u13_019', 19, 38, 134),
        ('l1u13_013', 20, 13, 132),
        ('bayna_textbook_v1u13_021', 21, 39, 139),
        ('l1u13_018', 22, 18, 136),
        ('l1u13_017', 23, 17, 136),
        ('l1u13_007', 24, 7, 134),
        ('l1u13_024', 25, 24, 134),
        ('l1u13_006', 26, 6, 136),
        ('l1u13_002', 27, 2, 132),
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
        if (pos == 17) {
          expect(
            word.bookReferences.any((ref) => ref['chapter'] == 10),
            isTrue,
          );
          expect(word.antonyms, contains('يَمِينٌ'));
          expect(word.additionalMeanings, anyElement(contains('جَنُوبِ')));
        }
        if (pos == 19) {
          expect(word.arabic, 'عُمْرَةً مَقْبُولَةً');
        }
        if (pos == 21) {
          expect(word.antonyms.single, 'شَرْقٌ');
        }
        if (pos == 3) {
          expect(word.arabic, 'إِقَامَةً طَيِّبَةً');
        }
        if (pos == 4) {
          expect(word.bookReferences.any((ref) => ref['chapter'] == 2), isTrue);
        }
        if (pos == 8) {
          expect(word.arabic, 'تَذَاكِرُ');
          expect(unit.any((item) => item.id == 'l1u13_003'), isTrue);
        }
      }
    },
  );
}
