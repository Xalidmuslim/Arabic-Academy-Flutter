import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Study index links exact forms without splitting existing cards', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 7);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 1 &&
        ref['part'] == 1 &&
        ref['chapter'] == 7 &&
        ref['source_type'] == 'print_textbook_index_position';
    final indexed = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      indexed.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(42, (i) => i + 1)),
    );
    expect(unit.where((word) => word.bookReferences.any(isIndex)), hasLength(41));
    for (final (id, position, index, page) in const [
      ('l1u7_011', 1, 11, 186),
      ('l1u3_025', 2, 33, 186),
      ('l1u7_021', 3, 21, 190),
      ('bayna_scan_v1_336', 4, 34, 186),
      ('bayna_print31_20261206_016', 5, 35, 190),
      ('l1u7_024', 6, 24, 186),
      ('bayna_print38_20261206_004', 7, 36, 186),
      ('l1u7_023', 8, 23, 186),
      ('bayna_textbook_v1u6_009', 9, 37, 193),
      ('bayna_textbook_v1u6_010', 10, 38, 193),
      ('bayna_textbook_v1u7_011', 11, 39, 186),
      ('l1u7_025', 12, 25, 186),
      ('ind_noun_education_20261025_009', 13, 40, 186),
      ('l1u7_010', 14, 10, 186),
      ('l1u7_012', 15, 12, 190),
      ('l1u7_012', 16, 41, 190),
      ('l1u7_004', 17, 4, 186),
      ('l1u8_026', 18, 42, 188),
      ('l1u7_031', 19, 31, 186),
      ('l1u7_017', 20, 17, 186),
      ('l1u7_030', 21, 30, 186),
      ('l1u3_026', 22, 43, 186),
      ('l1u7_013', 23, 13, 186),
      ('demo24', 24, 44, 186),
      ('ind_noun_education_20261025_005', 25, 45, 186),
      ('l1u4_005', 26, 5, 186),
      ('l1u7_009', 27, 9, 186),
      ('l1u7_026', 28, 26, 188),
      ('demo30', 29, 46, 186),
      ('l1u7_014', 30, 14, 188),
      ('bayna_textbook_v1u7_031', 31, 47, 188),
      ('bayna_textbook_v1u7_032', 32, 48, 188),
      ('bayna_textbook_v1u7_033', 33, 49, 186),
      ('l1u7_001', 34, 1, 187),
      ('l1u7_016', 35, 16, 190),
      ('l1u4_002', 36, 50, 190),
      ('l1u2_006', 37, 51, 186),
      ('l1u7_015', 38, 15, 190),
      ('ind_noun_education_20261025_008', 39, 52, 186),
      ('level1_topic1_032', 40, 22, 186),
      ('l1u11_004', 41, 53, 190),
      ('bayna_textbook_v1u7_042', 42, 54, 190),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => isIndex(ref) && ref['printed_glossary_position'] == position,
      );
      if (position == 16) {
        expect(ref['printed_headword'], 'حِصَصٌ');
        expect(word.arabic, 'حِصَّةٌ');
        expect(word.bookReferences.where(isIndex), hasLength(2));
      }
      expect(ref['index'], index);
      expect(ref['printed_glossary_position'], position);
      expect(ref['printed_glossary_page'], 236);
      expect(ref['pdf_glossary_page'], 258);
      expect(ref['printed_lesson_page'], page - 22);
      expect(ref['pdf_lesson_page'], page);
      if (position == 24) {
        expect(ref['printed_headword'], 'طَوِيلَةٌ');
        expect(word.antonyms, contains('قَصِيرٌ'));
      }
      if (position == 27) {
        expect(ref['printed_headword'], 'عُلُومٌ');
        expect(word.additionalMeanings, anyElement(contains('مَدْرَسِيَّةٍ')));
      }
      if (position == 34) {
        expect(word.additionalMeanings, anyElement(startsWith('عَمَلٌ فَنِّيٌّ')));
      }
      if (position == 39) {
        expect(ref['printed_headword'], 'مَوَادُّ دِرَاسِيَّةٌ');
      }
      if (position == 42) {
        expect(word.antonyms, anyElement(startsWith('يَوْمُ عُطْلَةٍ')));
      }
      if (position == 4) {
        expect(word.arabic, 'أَشْهُرٌ');
      }
      if (position == 8) {
        expect(word.antonyms, anyElement(startsWith('اِنْتَهَى')));
      }
      if (position == 9 || position == 10) {
        expect(ref['printed_headword'], position == 9 ? 'تَاسِعَةٌ' : 'ثَامِنَةٌ');
        expect(filterWordsByChapter(words, 1, 6).any((other) => other.id == id), isTrue);
      }
    }
  });
}
