import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'People and places index distinguishes forms and preserves original identities',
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
      final unit = filterWordsByChapter(words, 1, 11);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 1 &&
          ref['chapter'] == 11 &&
          ref['part'] == 2 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(41, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in const [
        ('l1u11_016', 1, 16, 82),
        ('l1u11_008', 2, 8, 80),
        ('l1u11_019', 3, 19, 78),
        ('bayna_scan_v1_296', 4, 31, 82),
        ('bayna_scan_v1_351', 5, 32, 78),
        ('l1u11_017', 6, 17, 78),
        ('l1u10_019', 7, 33, 78),
        ('level1_topic1_006', 8, 34, 78),
        ('bayna_textbook_v1u11_009', 9, 35, 85),
        ('l1u11_020', 10, 20, 80),
        ('bayna_textbook_v1u11_011', 11, 38, 78),
        ('l1u11_015', 12, 15, 82),
        ('level1_topic1_007', 13, 36, 80),
        ('ind_noun_transport_20261026_109', 14, 37, 81),
        ('bayna_textbook_v1u11_015', 15, 39, 85),
        ('bayna_textbook_v1u11_016', 16, 40, 85),
        ('l1u11_002', 17, 2, 79),
        ('l1u11_006', 18, 6, 78),
        ('l1u11_021', 19, 21, 80),
        ('bayna_textbook_v1u11_020', 20, 43, 85),
        ('l1u2_005', 21, 41, 78),
        ('l1u3_027', 22, 42, 80),
        ('bayna_textbook_v1u11_023', 23, 44, 85),
        ('bayna_textbook_v1u11_024', 24, 45, 82),
        ('bayna_textbook_v1u11_025', 25, 46, 85),
        ('l1u11_014', 26, 14, 82),
        ('l1u11_005', 27, 5, 78),
        ('l1u11_026', 28, 26, 80),
        ('l1u11_009', 29, 9, 82),
        ('l1u11_011', 30, 11, 82),
        ('bayna_textbook_v1u11_031', 31, 47, 82),
        ('bayna_textbook_v1u11_032', 32, 48, 82),
        ('bayna_textbook_v1u11_033', 33, 49, 78),
        ('l1u11_001', 34, 1, 78),
        ('l1u11_003', 35, 3, 78),
        ('l1u11_010', 36, 10, 82),
        ('bayna_textbook_v1u11_037', 37, 50, 83),
        ('l1u11_013', 38, 13, 82),
        ('l1u11_012', 39, 12, 82),
        ('l1u11_028', 40, 28, 78),
        ('bayna_textbook_v1u11_041', 41, 51, 82),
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
        if (pos == 3) {
          expect(word.additionalMeanings, anyElement(contains('فَتْرَةً')));
        }
        if (pos == 4) {
          expect(word.arabic, 'أَسْوَاقٌ');
          expect(words.any((item) => item.arabic == 'سُوقٌ'), isTrue);
        }
        if (pos == 7 || pos == 8 || pos == 13) {
          expect(
            word.bookReferences.any(
              (ref) => ref['chapter'] == (pos == 7 ? 10 : 1),
            ),
            isTrue,
          );
        }
        if (pos == 13) {
          expect(ref['printed_headword'], 'جِنْسِيَّةٌ (وَثِيقَة)');
          expect(word.id, isNot('ind_noun_transport_20261026_109'));
        }
        if (pos == 21) {
          expect(ref['printed_headword'], 'سَعِيدًا');
          expect(word.arabic, 'سَعِيدٌ');
        }
        if (pos == 24) {
          expect(word.arabic, 'شَرِكَاتٌ');
          expect(words.any((item) => item.arabic == 'شَرِكَةٌ'), isTrue);
        }
        if (pos == 31) {
          expect(word.arabic, 'لَكِنْ');
        }
        if (pos == 33) {
          expect(word.arabic, 'مَا رَأْيُكَ؟');
          expect(unit.any((item) => item.id == 'l1u11_002'), isTrue);
        }
        if (pos == 41) {
          expect(word.arabic, 'هَوَاءٌ');
          expect(word.synonyms.single, contains('جَوٌّ'));
        }
        if (pos == 9) {
          expect(word.arabic, 'بَيْضَاءُ');
          expect(word.antonyms.single, contains('سَوْدَاءُ'));
        }
      }
    },
  );
}
