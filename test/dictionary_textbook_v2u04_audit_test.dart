import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test(
    'Level two city life index preserves confirmed forms and IDs',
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
      final unit = filterWordsByChapter(words, 2, 4);
      bool isIndex(Map<String, dynamic> ref) =>
          ref['book'] == 2 &&
          ref['chapter'] == 4 &&
          ref['part'] == 1 &&
          ref['source_type'] == 'print_textbook_index_position';
      final refs = unit.expand((word) => word.bookReferences).where(isIndex);
      expect(
        refs.map((ref) => ref['printed_glossary_position']),
        unorderedEquals(List.generate(57, (i) => i + 1)),
      );
      for (final (id, pos, ix, pdf) in [
        ('bayna_print39_20261207_010', 1, 50, 109),
        ('bayna_scan_v1_022', 2, 51, 113),
        ('bayna_print48_20261207_004', 3, 52, 109),
        ('bayna_textbook_v2u04_004', 4, 53, 109),
        ('l3u11_030', 5, 54, 113),
        ('bayna_scan_v1_572', 6, 55, 113),
        ('bayna_textbook_v2u04_007', 7, 56, 113),
        ('bayna_textbook_v2u04_008', 8, 57, 113),
        ('bayna_print33_20261206_011', 9, 58, 113),
        ('bayna_print60_20261207_006', 10, 59, 109),
        ('l1u3_038', 11, 60, 100),
        ('bayna_textbook_v2u04_012', 12, 61, 105),
        ('bayna_textbook_v2u04_013', 13, 62, 100),
        ('l2u03_021', 14, 63, 100),
        ('bayna_textbook_v2u04_015', 15, 64, 100),
        ('bayna_textbook_v2u04_016', 16, 65, 100),
        ('ind_noun_transport_20261026_027', 17, 66, 109),
        ('bayna_textbook_v2u04_018', 18, 67, 105),
        ('bayna_textbook_v2u04_019', 19, 68, 109),
        ('bayna_textbook_v2u04_020', 20, 69, 100),
        ('editorial_agriculture_20261026_070', 21, 70, 105),
        ('bayna_textbook_v2u04_022', 22, 71, 105),
        ('bayna_textbook_v2u04_023', 23, 72, 109),
        ('l2u13_015', 24, 73, 105),
        ('bayna_textbook_v2u04_025', 25, 74, 100),
        ('bayna_textbook_v2u04_026', 26, 75, 113),
        ('l2u04_022', 27, 22, 109),
        ('editorial_verbs_nature_20261025_001', 28, 76, 0),
        ('l2u04_039', 29, 39, 105),
        ('l1u3_027', 30, 77, 105),
        ('bayna_textbook_v2u04_031', 31, 78, 100),
        ('l1u8_006', 32, 79, 109),
        ('l2u04_024', 33, 24, 109),
        ('l2u09_001', 34, 80, 113),
        ('bayna_textbook_v2u04_035', 35, 81, 0),
        ('level1_topic1_022', 36, 82, 105),
        ('l1u7_009', 37, 83, 113),
        ('bayna_textbook_v2u04_038', 38, 84, 113),
        ('bayna_textbook_v2u04_039', 39, 85, 113),
        ('editorial_time_20261026_013', 40, 86, 105),
        ('bayna_textbook_v2u04_041', 41, 87, 113),
        ('bayna_textbook_v2u04_042', 42, 88, 109),
        ('bayna_textbook_v2u04_043', 43, 89, 113),
        ('bayna_textbook_v2u04_044', 44, 90, 0),
        ('bayna_textbook_v2u04_045', 45, 91, 113),
        ('bayna_textbook_v2u04_046', 46, 92, 113),
        ('bayna_textbook_v2u04_047', 47, 93, 113),
        ('bayna_textbook_v2u04_048', 48, 94, 105),
        ('bayna_textbook_v2u04_049', 49, 95, 109),
        ('bayna_textbook_v2u04_050', 50, 96, 105),
        ('bayna_textbook_v2u04_051', 51, 97, 105),
        ('bayna_textbook_v2u04_052', 52, 98, 100),
        ('l2u07_007', 53, 99, 105),
        ('l4draft01_018', 54, 100, 105),
        ('l3u03_032', 55, 101, 105),
        ('l3u03_005', 56, 102, 105),
        ('bayna_textbook_v2u04_057', 57, 103, 113),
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
      }
      expect(unit.length, 103);
      expect(unit.any((word) => word.id == 'l2u04_004'), isTrue);
    },
  );
}
