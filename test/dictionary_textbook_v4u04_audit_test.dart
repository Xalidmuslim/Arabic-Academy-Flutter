import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 4 verifies the opening glossary positions', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 4);
    for (final (id, pos, exact) in const [
      ('bayna_scan_v1_071', 1, 'أحاطَ / تُحيطُ'),
      ('bayna_print42_20261207_001', 2, 'الاحْتلال'),
      ('bayna_print04_08_restored_20261118_004', 3, 'أُحُد'),
      ('bayna_scan_v1_175', 4, 'الأَراضي'),
      ('bayna_scan_v1_183', 5, 'أَرْجاءِ'),
      ('bayna_scan_v1_266', 6, 'أَسْرَى'),
      ('bayna_scan_v1_335', 7, 'أَشْهَرُ'),
      ('bayna_print52_20261207_009', 8, 'اغْتَصَبَ'),
      ('bayna_scan_v1_551', 9, 'أَقْسَمَ'),
      ('bayna_print32_20261206_006', 10, 'أنارَ / يُنِيرَ'),
      ('bayna_textbook_v4u04_011', 11, 'بَدّد / يُبَدِّدُ'),
      ('bayna_textbook_v4u04_012', 12, 'الْبَصِيرُ'),
      ('bayna_textbook_v4u04_013', 13, 'بِقاعِ'),
      ('l1u10_029', 14, 'بَقِيَ'),
      ('bayna_textbook_v4u04_015', 15, 'البَقيعُ'),
      ('bayna_textbook_v4u04_016', 16, 'تَقَلُّبَ'),
      ('l1u16_007', 17, 'جَبَلُ'),
    ]) {
      final card = unit.singleWhere((w) => w.id == id);
      final ref = card.bookReferences.singleWhere(
        (ref) =>
            ref['source_type'] == 'print_textbook_index_position' &&
            ref['book'] == 4 &&
            ref['part'] == 1 &&
            ref['chapter'] == 4 &&
            ref['printed_glossary_position'] == pos,
      );
      expect(ref['printed_headword'], exact);
      expect(ref['printed_glossary_page'], 200);
      expect(ref['pdf_glossary_page'], 218);
      expect(ref['printed_lesson_page'], pos == 15 ? null : 69);
      expect(ref['pdf_lesson_page'], pos == 15 ? null : 87);
      expect(ref['index'], 36 + pos);
    }
    expect(unit.any((w) => w.id == 'bayna_scan_v1_076'), isFalse);
    final positions =
        unit
            .expand((word) => word.bookReferences)
            .where(
              (ref) =>
                  ref['source_type'] == 'print_textbook_index_position' &&
                  ref['book'] == 4 &&
                  ref['part'] == 1 &&
                  ref['chapter'] == 4,
            )
            .map((r) => r['printed_glossary_position'] as int)
            .toList()
          ..sort();
    expect(positions, [for (var pos = 1; pos <= 17; pos++) pos]);
  });
}
