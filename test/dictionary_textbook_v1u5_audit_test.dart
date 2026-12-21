import 'dart:convert';
import 'dart:io';

import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Food and drink index preserves matching forms and different senses',
    () {
      final manifest =
          jsonDecode(
                File('assets/data/corpus_manifest.json').readAsStringSync(),
              )
              as Map<String, dynamic>;
      final words = decodeAndMergeCorpora(
        (manifest['files'] as List<dynamic>)
            .cast<String>()
            .map((path) => File(path).readAsStringSync())
            .toList(),
      );
      final unit = filterWordsByChapter(words, 1, 5);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['part'] == 1 &&
          ref['chapter'] == 5 &&
          ref['source_type'] == 'print_textbook_index_position';
      final indexed = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        unit.where((word) => word.bookReferences.any(isIndex)),
        hasLength(54),
      );
      final outsideIndex =
          unit.where((word) => !word.bookReferences.any(isIndex));
      final lessonWords = outsideIndex.where(
        (word) => word.bookReferences.any(
          (ref) =>
              ref['book'] == 1 &&
              ref['chapter'] == 5 &&
              ref['source_type'] == 'print_textbook_lesson_word',
        ),
      );
      expect(
        lessonWords.map((word) => word.id),
        unorderedEquals([
          'l1u5_035',
          'bayna_textbook_v1u1_037',
          'bayna_textbook_v1u3_033',
          'bayna_print37_20261206_008',
          'bayna_textbook_v1u4_010',
          'l1u3_040',
          'l1u4_012',
          'l1u4_017',
          'l1u4_016',
          'demo31',
          'l1u3_033',
        ]),
      );
      expect(
        outsideIndex.where((word) => !lessonWords.contains(word)).map((word) => word.id),
        unorderedEquals([
          'l1u5_026', 'l1u5_027', 'l1u5_029', 'l1u5_032', 'l1u5_033',
          'l1u5_034', 'l1u5_036',
        ]),
      );
      expect(
        indexed.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(55, (i) => i + 1)),
      );
      for (final (id, position, index, page) in const [
        ('l1u5_008', 1, 8, 133),
        ('l1u5_025', 2, 25, 132),
        ('bayna_print37_20261206_015', 3, 38, 139),
        ('editorial_time_20261026_004', 4, 39, 139),
        ('l1u5_014', 5, 14, 135),
        ('bayna_textbook_v1u4_009', 6, 40, 139),
        ('bayna_textbook_v1u1_013', 7, 41, 132),
        ('bayna_textbook_v1u5_008', 8, 42, 132),
        ('l1u3_041', 9, 43, 137),
        ('bayna_textbook_v1u5_010', 10, 44, 137),
        ('l1u5_018', 11, 18, 135),
        ('bayna_textbook_v1u3_020', 12, 45, 139),
        ('l1u5_009', 13, 9, 133),
        ('l1u5_007', 14, 7, 137),
        ('bayna_textbook_v1u4_013', 15, 46, 139),
        ('l2u03_002', 16, 47, 137),
        ('l2u03_003', 17, 48, 137),
        ('bayna_textbook_v1u5_018', 18, 49, 132),
        ('l1u5_011', 19, 11, 137),
        ('l1u5_010', 20, 10, 134),
        ('l1u5_023', 21, 23, 138),
        ('l1u5_016', 22, 16, 134),
        ('bayna_textbook_v1u5_023', 23, 50, 134),
        ('l1u5_031', 24, 31, 135),
        ('l1u5_020', 25, 20, 136),
        ('bayna_textbook_v1u5_026', 26, 51, 134),
        ('l1u5_028', 27, 28, 134),
        ('l1u5_005', 28, 5, 132),
        ('bayna_textbook_v1u5_029', 29, 52, 134),
        ('bayna_textbook_v1u5_030', 30, 53, 136),
        ('l1u5_015', 31, 15, 134),
        ('l1u5_004', 32, 4, 132),
        ('l1u5_012', 33, 12, 134),
        ('l1u5_030', 34, 30, 134),
        ('l1u5_003', 35, 3, 132),
        ('l1u5_022', 36, 22, 138),
        ('l1u5_017', 37, 17, 134),
        ('l1u5_021', 38, 21, 138),
        ('bayna_textbook_v1u5_039', 39, 54, 132),
        ('l1u5_037', 40, 37, 136),
        ('l1u5_006', 41, 6, 137),
        ('l1u4_026', 42, 55, 136),
        ('bayna_textbook_v1u5_043', 43, 57, 132),
        ('l1u5_013', 44, 13, 134),
        ('l1u5_019', 45, 19, 136),
        ('l1u13_009', 46, 56, 134),
        ('editorial_daily_society_20261025_009', 47, 58, 134),
        ('l1u5_001', 48, 1, 132),
        ('bayna_textbook_v1u5_049', 49, 59, 136),
        ('l1u5_024', 50, 24, 138),
        ('bayna_textbook_v1u1_044', 51, 60, 132),
        ('l1u5_002', 52, 61, 132),
        ('l1u5_002', 53, 2, 132),
        ('l1u15_021', 54, 62, 132),
        ('l1u3_024', 55, 63, 132),
      ]) {
        final word = unit.singleWhere((word) => word.id == id);
        final ref = word.bookReferences.singleWhere(
          (ref) => isIndex(ref) && ref['printed_glossary_position'] == position,
        );
        expect(ref['index'], index);
        expect(ref['printed_glossary_position'], position);
        expect(ref['printed_glossary_page'], 236);
        expect(ref['pdf_glossary_page'], 258);
        expect(ref['printed_lesson_page'], page - 22);
        expect(ref['pdf_lesson_page'], page);
        if (position == 8) {
          expect(word.arabic, 'جِدًّا');
          expect(word.antonyms, isEmpty);
        }
        if (position == 10) {
          expect(word.arabic, 'جَوْعَانُ');
          expect(word.synonyms, contains('جَائِعٌ'));
          expect(word.antonyms, contains('شَبْعَانُ'));
        }
        if (position == 12) {
          expect(ref['printed_headword'], 'خَامِسَةٌ');
        }
        if (position == 14) {
          expect(word.additionalMeanings, anyElement(startsWith('لَحْمُ')));
        }
        if (position == 15) {
          expect(ref['printed_headword'], 'رَابِعَةٌ');
        }
        if (position == 18) {
          expect(word.arabic, 'سِتُّونَ');
          expect(ref['attribution_note'], contains('digits ٦٠'));
        }
        if (position == 20) {
          expect(word.additionalMeanings, anyElement(startsWith('لَحْمُ')));
        }
        if (position == 21) {
          expect(word.antonyms, anyElement(startsWith('نَحِيفٌ')));
        }
        if (position == 25) {
          expect(ref['printed_headword'], 'ضُيُوفٌ');
          expect(word.arabic, 'ضَيْفٌ');
        }
        if (position == 29) {
          expect(word.arabic, 'عَفْوًا');
        }
        if (position == 30) {
          expect(word.arabic, 'عَلَى');
          expect(word.additionalMeanings, hasLength(2));
        }
        if (position == 33) {
          expect(word.meaning, startsWith('ثِمَارٌ'));
        }
        if (position == 36) {
          expect(word.antonyms, contains('كَثِيرٌ'));
        }
        if (position == 38) {
          expect(word.antonyms, contains('قَلِيلٌ'));
        }
        if (position == 39) {
          expect(word.arabic, 'كِيلٌ');
          expect(ref['attribution_note'], contains('initial kasra'));
        }
        if (position == 40) {
          expect(ref['printed_headword'], 'لَا (نَاهِيَةٌ)');
          expect(
            word.bookReferences.where(
              (r) => r['book'] == 1 &&
                  r['source_type'] == 'print_textbook_index_position',
            ).map((r) => (r['chapter'], r['printed_glossary_position'])),
            unorderedEquals([(3, 41), (4, 28), (5, 40)]),
          );
        }
        if (position == 43) {
          expect(word.arabic, 'مِئَةٌ');
          expect(ref['attribution_note'], contains('digits ١٠٠'));
        }
        if (position == 46) {
          expect(ref['printed_headword'], 'مُسَافِرَةٌ');
          expect(word.grammar, anyElement(contains('مُسَافِرَةٌ')));
        }
        if (position == 47) {
          expect(ref['printed_headword'], 'مُضِيفَةٌ');
          expect(word.grammar, anyElement(contains('مُضِيفَةٌ')));
        }
        if (position == 49) {
          expect(word.arabic, 'نَا');
          expect(word.grammar.single, contains('جَرٍّ'));
        }
        if (position == 50) {
          expect(word.antonyms, anyElement(startsWith('سَمِينٌ')));
        }
        if (position == 52 || position == 53) {
          expect(
            ref['printed_headword'],
            position == 52 ? 'وَجَبَاتٌ' : 'وَجْبَةٌ',
          );
          expect(word.bookReferences.where(isIndex), hasLength(2));
          expect(word.chapterOrderFor(1, 5), 2);
          expect(unit.where((word) => word.id == 'l1u5_002'), hasLength(1));
        }
        if (position == 4) {
          expect(
            word.meaning,
            'وَحْدَةٌ زَمَنِيَّةٌ تُعَادِلُ جُزْءًا مِنْ سِتِّينَ جُزْءًا مِنَ الدَّقِيقَةِ.',
          );
          expect(word.additionalMeanings, anyElement(startsWith('صِفَةٌ')));
        }
        if (position == 6) {
          expect(ref['printed_headword'], 'ثَالِثَةٌ');
          expect(
            word.bookReferences.any(
              (ref) =>
                  ref['book'] == 1 &&
                  ref['chapter'] == 4 &&
                  ref['printed_glossary_position'] == 9,
            ),
            isTrue,
          );
        }
        if (position == 7) {
          expect(ref['printed_headword'], 'ثَلَاثٌ');
          expect(
            word.bookReferences.any(
              (ref) =>
                  ref['book'] == 1 &&
                  ref['chapter'] == 1 &&
                  ref['printed_glossary_position'] == 13,
            ),
            isTrue,
          );
        }
      }
    },
  );
}
