import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Level two recreation index preserves confirmed forms and IDs',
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
      final unit = filterWordsByChapter(words, 2, 2);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 2 &&
          ref['chapter'] == 2 &&
          ref['part'] == 1 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(60, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in [
        ('bayna_scan_v1_016', 1, 41, 61),
        ('editorial_verbs_social_20261025_063', 2, 42, 52),
        ('bayna_textbook_v2u02_003', 3, 43, 55),
        ('bayna_scan_v1_163', 4, 44, 65),
        ('bayna_scan_v1_172', 5, 45, 61),
        ('l3u01_017', 6, 46, 52),
        ('bayna_print50_20261207_007', 7, 47, 65),
        ('bayna_scan_v1_429', 8, 48, 65),
        ('ind_noun_technology_20261026_063', 9, 49, 65),
        ('bayna_scan_v1_490', 10, 50, 52),
        ('bayna_scan_v1_500', 11, 51, 52),
        ('bayna_textbook_v2u02_012', 12, 52, 57),
        ('l3u09_015', 13, 53, 52),
        ('bayna_print33_20261206_015', 14, 54, 57),
        ('bayna_print35_20261206_018', 15, 55, 65),
        ('bayna_textbook_v2u02_016', 16, 56, 61),
        ('bayna_textbook_v2u02_017', 17, 57, 65),
        ('l2u02_001', 18, 1, 52),
        ('l2u02_021', 19, 21, 65),
        ('l2u02_009', 20, 9, 61),
        ('editorial_verbs_home_20261025_064', 21, 58, 65),
        ('l2u03_023', 22, 59, 52),
        ('bayna_textbook_v2u02_023', 23, 60, 65),
        ('bayna_textbook_v2u02_024', 24, 61, 65),
        ('l1u11_002', 25, 62, 52),
        ('bayna_textbook_v2u02_026', 26, 63, 57),
        ('l1u12_023', 27, 64, 61),
        ('bayna_textbook_v2u02_028', 28, 65, 57),
        ('ind_noun_environment_20261026_064', 29, 66, 65),
        ('l1u6_017', 30, 67, 52),
        ('bayna_textbook_v2u02_031', 31, 68, 57),
        ('l2u02_019', 32, 19, 57),
        ('bayna_textbook_v2u02_033', 33, 69, 65),
        ('l2u06_002', 34, 70, 57),
        ('l3u08_016', 35, 71, 52),
        ('bayna_textbook_v2u02_036', 36, 72, 57),
        ('bayna_textbook_v2u02_037', 37, 73, 0),
        ('l2u15_021', 38, 74, 65),
        ('bayna_textbook_v2u02_039', 39, 75, 52),
        ('bayna_textbook_v2u02_040', 40, 76, 57),
        ('bayna_textbook_v2u02_041', 41, 77, 61),
        ('bayna_textbook_v2u02_042', 42, 78, 57),
        ('bayna_textbook_v2u02_043', 43, 79, 52),
        ('bayna_textbook_v2u02_044', 44, 80, 57),
        ('l4draft06_010', 45, 81, 57),
        ('semantic_polysemy_20261025_037', 46, 82, 57),
        ('bayna_textbook_v2u02_047', 47, 83, 61),
        ('bayna_textbook_v2u02_048', 48, 84, 61),
        ('l2u02_007', 49, 7, 57),
        ('bayna_textbook_v2u02_050', 50, 85, 65),
        ('bayna_textbook_v2u02_051', 51, 86, 57),
        ('bayna_textbook_v2u02_052', 52, 87, 65),
        ('bayna_textbook_v2u02_053', 53, 88, 61),
        ('bayna_textbook_v2u02_054', 54, 89, 61),
        ('editorial_verbs_learning_20261025_025', 55, 90, 61),
        ('bayna_textbook_v2u02_056', 56, 91, 65),
        ('l3u11_025', 57, 92, 52),
        ('semantic_polysemy_20261025_026', 58, 93, 52),
        ('l2u02_014', 59, 14, 57),
        ('bayna_textbook_v2u02_060', 60, 94, 65),
      ]) {
        final word = unit.singleWhere((word) => word.id == id);
        final ref = word.bookReferences.singleWhere(
          (ref) => isIndex(ref) && ref['printed_glossary_position'] == pos,
        );
        expect(ref['index'], ix);
        expect(ref['printed_glossary_page'], 200);
        expect(ref['pdf_glossary_page'], 228);
        expect(ref['printed_lesson_page'], pdf == 0 ? isNull : pdf - 28);
        expect(ref['pdf_lesson_page'], pdf == 0 ? isNull : pdf);
        if (pos == 1) {
          expect(word.collocations.any((x) => x.contains('الْأَبْوَابِ')), isTrue);
        }
        if (pos == 3) {
          expect(word.additionalMeanings, isNotEmpty);
        }
        if (pos == 6) {
          expect(word.bookReferences.any((ref) => ref['book'] == 3 && ref['chapter'] == 1), isTrue);
        }
        if (pos == 9) {
          expect(word.collocations.any((x) => x.contains('الطَّعَامِ')), isTrue);
        }
      }
    },
  );
}
