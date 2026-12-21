import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Prayer index preserves both meanings of sorry and original IDs', () {
    final manifest =
        jsonDecode(File('assets/data/corpus_manifest.json').readAsStringSync())
            as Map<String, dynamic>;
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List<dynamic>)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 1, 6);
    bool isIndex(Map<String, dynamic> ref) =>
        ref['book'] == 1 &&
        ref['part'] == 1 &&
        ref['chapter'] == 6 &&
        ref['source_type'] == 'print_textbook_index_position';
    final indexed = unit.expand((word) => word.bookReferences).where(isIndex);
    expect(
      indexed.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(37, (i) => i + 1)),
    );
    expect(unit.where((word) => word.bookReferences.any(isIndex)), hasLength(37));
    expect(unit, hasLength(120));
    for (final (id, position, index, page) in const [
      ('l1u6_012', 1, 12, 158),
      ('bayna_textbook_v1u6_002', 2, 34, 162),
      ('bayna_scan_v1_516', 3, 35, 162),
      ('bayna_textbook_v1u6_004', 4, 36, 160),
      ('bayna_textbook_v1u6_005', 5, 37, 160),
      ('l1u6_019', 6, 19, 162),
      ('bayna_textbook_v1u6_007', 7, 38, 158),
      ('demo21', 8, 9, 162),
      ('bayna_textbook_v1u6_009', 9, 39, 165),
      ('bayna_textbook_v1u6_010', 10, 40, 165),
      ('bayna_textbook_v1u6_011', 11, 41, 158),
      ('bayna_textbook_v1u6_012', 12, 42, 162),
      ('bayna_textbook_v1u6_013', 13, 43, 165),
      ('bayna_textbook_v1u6_014', 14, 44, 165),
      ('level1_topic1_037', 15, 11, 158),
      ('l1u6_008', 16, 8, 162),
      ('l1u4_001', 17, 45, 158),
      ('l1u6_006', 18, 6, 160),
      ('l1u6_022', 19, 22, 158),
      ('bayna_textbook_v1u6_020', 20, 46, 165),
      ('l1u6_025', 21, 25, 158),
      ('l1u6_023', 22, 23, 158),
      ('l1u4_015', 23, 47, 158),
      ('bayna_textbook_v1u6_024', 24, 48, 158),
      ('demo20', 25, 10, 162),
      ('l1u6_027', 26, 27, 162),
      ('bayna_textbook_v1u1_026', 27, 49, 160),
      ('l1u6_001', 28, 1, 158),
      ('l1u6_032', 29, 32, 160),
      ('l1u6_007', 30, 7, 162),
      ('bayna_textbook_v1u6_031', 31, 50, 160),
      ('bayna_textbook_v1u6_032', 32, 51, 160),
      ('bayna_textbook_v1u6_033', 33, 52, 162),
      ('l1u6_024', 34, 24, 158),
      ('l1u6_031', 35, 31, 160),
      ('l1u6_026', 36, 26, 158),
      ('level1_topic1_036', 37, 53, 158),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(isIndex);
      expect(ref['index'], index);
      expect(ref['printed_glossary_position'], position);
      expect(ref['printed_glossary_page'], 236);
      expect(ref['pdf_glossary_page'], 258);
      expect(ref['printed_lesson_page'], page - 22);
      expect(ref['pdf_lesson_page'], page);
      if (position == 4) {
        expect(word.arabic, 'إِلَى أَيْنَ');
        expect(word.synonyms, isEmpty);
      }
      if (position == 5) {
        expect(word.arabic, 'إِنْ شَاءَ اللَّهُ');
        expect(word.antonyms, isEmpty);
      }
      if (position == 7) {
        expect(word.arabic, 'بِجَانِبِ');
        expect(unit.any((other) => other.id == 'l1u6_002'), isTrue);
      }
      if (position == 8) {
        expect(word.antonyms, contains('قَرِيبٌ'));
        expect(word.synonyms, contains('نَاءٍ'));
      }
      if (const [9, 10, 13, 14].contains(position)) {
        expect(word.synonyms, isEmpty);
        expect(word.antonyms, isEmpty);
      }
      if (position == 10) {
        expect(word.arabic, 'ثَامِنٌ');
      }
      if (position == 11) {
        expect(word.arabic, 'جَزَاكَ اللَّهُ خَيْرًا');
      }
      if (position == 16) {
        expect(word.antonyms, contains('خَاطِئٌ'));
      }
      if (position == 17) {
        expect(word.arabic, 'صَلَاةٌ');
        expect(ref['printed_headword'], 'صَلَوَاتٌ');
        expect(filterWordsByChapter(words, 1, 4).any((other) => other.id == id), isTrue);
      }
      if (const [19, 21, 22].contains(position)) {
        expect(word.additionalMeanings, anyElement(startsWith('صَلَاةٌ مَفْرُوضَةٌ')));
        expect(word.synonyms, anyElement(startsWith('صَلَاةُ')));
        if (position == 22) {
          expect(word.additionalMeanings, anyElement(startsWith('فَتْرَةٌ')));
          expect(word.additionalMeanings, anyElement(startsWith('الضَّغْطُ')));
        }
      }
      if (position == 24) {
        expect(word.arabic, 'فِكْرَةٌ طَيِّبَةٌ');
        expect(unit.any((other) => other.id == 'l1u6_003'), isTrue);
      }
      if (position == 26) {
        expect(word.antonyms, contains('نَشِيطٌ'));
      }
      if (position == 27) {
        expect(word.arabic, 'لِـ');
        expect(word.synonyms, anyElement(startsWith('مِنْ أَجْلِ')));
        expect(filterWordsByChapter(words, 1, 1).any((other) => other.id == id), isTrue);
      }
      if (position == 28) {
        expect(word.antonyms, contains('نَهَارٌ'));
      }
      if (position == 33) {
        expect(word.arabic, 'مَعَ');
        expect(word.additionalMeanings, anyElement(contains('طُلُوعِ الشَّمْسِ')));
      }
      if (position == 36) {
        expect(word.synonyms, anyElement(startsWith('سَاعَةٌ')));
      }
      if (position == 37) {
        expect(filterWordsByChapter(words, 1, 1).any((other) => other.id == id), isTrue);
        expect(word.antonyms, contains('رَفَعَ'));
      }
      if (position == 2) {
        expect(word.arabic, 'آسِفٌ');
        expect(word.additionalMeanings, hasLength(1));
        expect(word.synonyms, anyElement(startsWith('نَادِمٌ')));
      }
    }
  });
}
