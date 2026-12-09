import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Hajj and Umrah index distinguishes ordinal numbers and existing identities',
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
      final unit = filterWordsByChapter(words, 1, 14);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 14 &&
          ref['part'] == 2 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(56, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in const [
        ('bayna_textbook_v1u14_001', 1, 25, 165),
        ('bayna_scan_v1_077', 2, 26, 165),
        ('bayna_print09_13_restored_20261119_007', 3, 27, 165),
        ('bayna_scan_v1_338', 4, 28, 158),
        ('bayna_print52_20261207_001', 5, 29, 160),
        ('bayna_textbook_v1u14_006', 6, 30, 160),
        ('bayna_textbook_v1u14_007', 7, 31, 165),
        ('bayna_textbook_v1u14_008', 8, 32, 162),
        ('bayna_textbook_v1u14_009', 9, 33, 162),
        ('bayna_textbook_v1u14_010', 10, 34, 165),
        ('bayna_textbook_v1u14_011', 11, 35, 165),
        ('bayna_textbook_v1u14_012', 12, 36, 166),
        ('bayna_textbook_v1u14_013', 13, 37, 163),
        ('bayna_textbook_v1u14_014', 14, 38, 162),
        ('bayna_textbook_v1u14_015', 15, 39, 160),
        ('bayna_textbook_v1u14_016', 16, 40, 158),
        ('editorial_textiles_20261025_059', 17, 41, 160),
        ('bayna_textbook_v1u14_018', 18, 42, 165),
        ('l1u14_022', 19, 22, 162),
        ('semantic_polysemy_20261025_002', 20, 43, 160),
        ('bayna_textbook_v1u14_021', 21, 44, 163),
        ('bayna_textbook_v1u14_022', 22, 45, 163),
        ('bayna_textbook_v1u14_023', 23, 46, 158),
        ('l1u14_021', 24, 21, 162),
        ('bayna_textbook_v1u14_025', 25, 47, 162),
        ('bayna_textbook_v1u14_026', 26, 48, 165),
        ('bayna_textbook_v1u14_027', 27, 49, 165),
        ('l1u14_014', 28, 14, 158),
        ('l2u12_027', 29, 50, 160),
        ('bayna_textbook_v1u14_030', 30, 51, 162),
        ('l3u02_015', 31, 52, 162),
        ('bayna_textbook_v1u14_032', 32, 53, 158),
        ('editorial_astronomy_20261026_014', 33, 54, 163),
        ('editorial_sports_20261026_013', 34, 55, 160),
        ('l2u11_029', 35, 56, 164),
        ('l1u14_006', 36, 6, 160),
        ('bayna_textbook_v1u14_037', 37, 57, 158),
        ('bayna_textbook_v1u14_038', 38, 58, 162),
        ('bayna_textbook_v1u14_039', 39, 59, 162),
        ('bayna_textbook_v1u14_040', 40, 60, 162),
        ('l1u14_008', 41, 8, 162),
        ('bayna_textbook_v1u14_042', 42, 61, 162),
        ('l1u16_001', 43, 62, 158),
        ('l3u02_016', 44, 63, 162),
        ('bayna_textbook_v1u14_045', 45, 64, 162),
        ('l1u14_003', 46, 3, 158),
        ('editorial_textiles_20261025_058', 47, 65, 160),
        ('bayna_textbook_v1u14_048', 48, 66, 160),
        ('l1u14_007', 49, 7, 160),
        ('l1u14_011', 50, 11, 162),
        ('bayna_textbook_v1u14_051', 51, 67, 158),
        ('l1u14_010', 52, 10, 162),
        ('bayna_textbook_v1u14_053', 53, 68, 160),
        ('l1u14_012', 54, 12, 162),
        ('l2u04_041', 55, 69, 160),
        ('bayna_textbook_v1u14_056', 56, 70, 162),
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
          expect(word.arabic, 'اِثْنَا عَشَرَ');
          expect(word.grammar, anyElement(contains('اِثْنَيْ')));
        }
        if (pos == 5) {
          expect(ref['printed_headword'], 'اِعْتَمَرَ / يَعْتَمِرُ');
          expect(word.synonyms, anyElement(contains('تَعَمَّرَ')));
        }
        if (pos == 9) {
          expect(word.arabic, 'ثَانِيَ عَشَرَ');
          expect(word.grammar, anyElement(contains('ثَانِيَةَ عَشْرَةَ')));
        }
        if (pos == 11) {
          expect(word.arabic, 'ثَمَانِيَةَ عَشَرَ');
          expect(word.grammar, anyElement(contains('ثَمَانِيَ عَشْرَةَ')));
        }
        if (pos == 13) {
          expect(word.synonyms, contains('جَمْرَةُ الْعَقَبَةِ'));
          expect(word.antonyms, isEmpty);
        }
        if (pos == 14) {
          expect(word.arabic, 'جَمْعًا');
          expect(word.meaning, contains('صَلَاتَيْنِ'));
        }
        if (pos == 17) {
          expect(word.arabic, 'خَلَعَ');
          expect(ref['printed_headword'], 'خَلَعَ / يَخْلَعُ');
          expect(word.additionalMeanings, anyElement(contains('مَنْصِبٍ')));
          expect(word.antonyms, anyElement(contains('لَبِسَ')));
        }
        if (pos == 20) {
          expect(word.arabic, 'رَأْسٌ');
          expect(word.additionalMeanings, isNotEmpty);
        }
        if (pos == 21) {
          expect(word.arabic, 'رُؤُوسٌ');
          expect(ref['printed_headword'], 'رُؤُوس');
          expect(word.synonyms, anyElement(contains('أَرْؤُسٌ')));
        }
        if (pos == 22) {
          expect(word.arabic, 'رَجُلٌ');
        }
        if (pos == 24) {
          expect(ref['printed_headword'], 'رَمَى / يَرْمِي');
        }
        if (pos == 25) {
          expect(word.arabic, 'الزَّوَالُ');
          expect(word.meaning, contains('انْتِصَافِ النَّهَارِ'));
        }
        if (pos == 29) {
          expect(word.bookReferences.any((ref) => ref['book'] == 2), isTrue);
          expect(word.additionalMeanings, anyElement(contains('الْمَرْوَةِ')));
        }
        if (pos == 31) {
          expect(word.bookReferences.any((ref) => ref['book'] == 3), isTrue);
          expect(word.antonyms, contains('غُرُوبُ الشَّمْسِ'));
        }
        if (pos == 8) {
          expect(word.arabic, 'ثَالِثَ عَشَرَ');
          expect(word.grammar, anyElement(contains('نَعْتًا')));
        }
      }
    },
  );
}
