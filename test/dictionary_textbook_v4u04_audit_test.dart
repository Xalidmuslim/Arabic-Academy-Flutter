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
      ('bayna_textbook_v4u04_018', 18, 'جِوارِ'),
      ('bayna_textbook_v4u04_019', 19, 'حُجّاجِ'),
      ('bayna_textbook_v4u04_020', 20, 'حَرَمُ'),
      ('bayna_textbook_v4u04_021', 21, 'حِلٌّ'),
      ('bayna_textbook_v4u04_022', 22, 'رِحالُ'),
      ('bayna_textbook_v4u04_023', 23, 'سَمِيعُ'),
      ('bayna_textbook_v4u04_024', 24, 'شَتّى'),
      ('bayna_textbook_v4u04_025', 25, 'شَطْرَ'),
      ('bayna_textbook_v4u04_026', 26, 'ضِفّة'),
      ('bayna_textbook_v4u04_027', 27, 'ضَمِن / يَضْمَنُ'),
      ('l2u09_001', 28, 'عَالَمين'),
      ('bayna_textbook_v4u04_029', 29, 'عَبْر'),
      ('editorial_verbs_learning_20261025_074', 30, 'عَدّ / يَعُدّ'),
      ('l2u11_027', 31, 'فَريضَة'),
      ('bayna_textbook_v4u04_032', 32, 'قُباء'),
      ('bayna_textbook_v4u04_033', 33, 'قَبْرُ'),
      ('bayna_textbook_v4u04_034', 34, 'القُدْسُ'),
      ('demo19', 35, 'قَديمَةُ'),
      ('bayna_textbook_v4u04_036', 36, 'قَسَّمَ / يقسِّمُ'),
      ('bayna_textbook_v4u04_037', 37, 'كُفْر'),
      ('bayna_textbook_v4u04_038', 38, 'مُبَارَك'),
      ('bayna_textbook_v4u04_039', 39, 'مَبْعَثُ'),
      ('bayna_textbook_v4u04_040', 40, 'مَجيدُ'),
      ('bayna_textbook_v4u04_042', 42, 'مَسْقَطُ'),
      ('l4draft08_023', 43, 'مَعالمِ'),
      ('bayna_textbook_v4u04_044', 44, 'مُعْتَمِر'),
      ('bayna_textbook_v3u03_039', 45, 'مَقْبَرَةُ'),
      ('bayna_textbook_v4u04_046', 46, 'مَقَرّ'),
      ('bayna_textbook_v2u07_049', 47, 'ملايين'),
      ('l2u11_010', 48, 'نبيٌ'),
      ('semantic_polysemy_20261025_035', 49, 'نُور'),
      ('l3u01_013', 50, 'هُدى'),
      ('bayna_textbook_v4u04_051', 51, 'هفا / يَهفو'),
      ('editorial_earth_20261025_b_019', 52, 'وَادٍ'),
      ('bayna_textbook_v4u04_053', 53, 'يَهود'),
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
      final pdf = switch (pos) {
        15 || 27 || 33 || 45 || 52 => null,
        18 => 99,
        20 => 93,
        _ => 87,
      };
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 18);
      expect(ref['pdf_lesson_page'], pdf);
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
    expect(positions, [for (var pos = 1; pos <= 53; pos++) if (pos != 41) pos]);
  });
}
