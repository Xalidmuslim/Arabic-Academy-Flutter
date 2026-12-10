import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index9(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 9 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 9 uses confirmed headwords, senses and source pages', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 9);
    final refs = unit.expand((word) => word.bookReferences).where(index9);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(68, (i) => i + 1)));
    expect(unit.length, 95);

    for (final (id, pos, pdf, headword) in [
      ('l2u03_038', 1, 35, 'اِتَّفَقَ / يَتَّفِقُ'),
      ('bayna_scan_v1_115', 2, 31, 'أَخْبَار'),
      ('bayna_scan_v1_160', 3, 35, 'أَدَّى / يُؤَدِّي'),
      ('bayna_scan_v1_195', 4, 31, 'أَرْسَلَ / يُرْسِلُ'),
      ('bayna_print09_13_restored_20261119_014', 5, 39, 'أَسْرَعُ'),
      ('bayna_scan_v1_346', 6, 39, 'أَصِحَّاء'),
      ('bayna_scan_v1_493', 7, 39, 'أَغْنِيَاء'),
      ('bayna_textbook_v2u09_008', 8, 0, 'أَقَلُّ'),
      ('bayna_textbook_v2u09_009', 9, 39, 'أَقَلّ (مَا أَقَلَّ)'),
      ('l2u04_044', 10, 39, 'اِنْطَلَقَ / يَنْطَلِقُ'),
      ('bayna_textbook_v2u09_011', 11, 26, 'بَرِيد إِلِكْتُرُونِيّ'),
      ('bayna_textbook_v2u09_012', 12, 31, 'بَطِيئَة'),
      ('bayna_textbook_v2u09_013', 13, 26, 'بَعَثَ / يَبْعَثُ'),
      ('l2u04_043', 14, 39, 'تَجَوَّلَ / يَتَجَوَّلُ'),
      ('bayna_textbook_v2u09_015', 15, 39, 'تَقَاتَلَ / يَتَقَاتَلُ'),
      (
        'editorial_verbs_nature_20261025_059',
        16,
        31,
        'تَكَوَّنَ / يَتَكَوَّنُ',
      ),
      ('l4draft04_018', 17, 35, 'تَنْمِيَة'),
      ('l1u6_002', 18, 39, 'جَانِب'),
      ('bayna_textbook_v2u09_019', 19, 31, 'جَعَلَ / يَجْعَلُ'),
      ('l3u10_013', 20, 31, 'جَمَلٌ'),
      ('bayna_textbook_v2u09_021', 21, 39, 'جَهْل'),
      ('l3u01_019', 22, 35, 'حُجّة'),
      ('bayna_textbook_v2u09_023', 23, 39, 'حَرْب'),
      ('bayna_textbook_v2u09_024', 24, 31, 'حِمار'),
      ('bayna_textbook_v2u09_025', 25, 31, 'حَمامٌ زاجِل'),
      ('l1u7_010', 26, 26, 'حَواسيب'),
      ('l3u10_002', 27, 31, 'حَيَوانات'),
      ('bayna_textbook_v2u09_028', 28, 39, 'رَخاء'),
      ('l2u04_021', 29, 26, 'رَسائِل'),
      ('l2u04_021', 30, 26, 'رِسالَة'),
      ('editorial_verbs_learning_20261025_030', 31, 35, 'رَفَضَ / يَرْفُضُ'),
      ('bayna_textbook_v2u09_032', 32, 35, 'ساخِن'),
      ('ind_noun_transport_20261026_090', 33, 31, 'سُفُن'),
      ('ind_noun_technology_20261026_006', 34, 26, 'شاشَة'),
      ('bayna_textbook_v2u09_035', 35, 26, 'الشَّبَكَة الدَّوْلِيَّة'),
      ('bayna_textbook_v2u09_035', 36, 0, 'شبكة دولية'),
      ('bayna_textbook_v2u09_037', 37, 39, 'صاحِب'),
      ('l2u06_027', 38, 31, 'صَنَعَ / يَصْنَعُ'),
      ('l2u07_004', 39, 31, 'صَوْت'),
      ('l1u8_024', 40, 39, 'طارَ / يَطِيرُ'),
      ('semantic_polysemy_20261025_027', 41, 31, 'ظُهور'),
      ('ind_noun_transport_20261026_055', 42, 31, 'عَجَلات'),
      ('editorial_sports_20261026_100', 43, 31, 'عَدّاء'),
      ('bayna_textbook_v2u09_044', 44, 31, 'عَرَبات'),
      ('l3u05_021', 45, 26, 'عَناوين'),
      ('l2u09_002', 46, 35, 'عَوْلَمَة'),
      ('bayna_textbook_v2u09_047', 47, 35, 'فَرَضَ / يَفْرِضُ'),
      ('ind_noun_community_20261026_037', 48, 39, 'فَقْر'),
      ('bayna_textbook_v2u02_040', 49, 26, 'فَوائِد'),
      ('bayna_textbook_v2u09_050', 50, 0, 'فيل'),
      ('l2u09_003', 51, 31, 'قَارَّة'),
      ('bayna_textbook_v2u09_052', 52, 0, 'ما أَجْمَلَ'),
      ('l4u13_009', 53, 35, 'مُتَحَدِّث'),
      ('ind_adjective_material_20261025_096', 54, 27, 'مُتَّصِلَة'),
      ('l2u16_015', 55, 31, 'مُحَرِّك'),
      ('bayna_textbook_v2u09_056', 56, 31, 'مَراكِبُ شِراعِيَّة'),
      ('bayna_textbook_v2u09_057', 57, 0, 'مَرَاكِزُ الْبَحْث'),
      ('l2u01_006', 58, 39, 'مَرَض'),
      ('l1u6_007', 59, 39, 'مَرْضى'),
      ('ind_noun_transport_20261026_003', 60, 31, 'مَرْكَبات'),
      ('l2u06_009', 61, 0, 'مُزارِع'),
      ('bayna_textbook_v2u09_062', 62, 39, 'مَلَكَ / يَمْلِكُ'),
      ('editorial_daily_travel_20261025_025', 63, 0, 'نافِذة'),
      ('editorial_daily_education_20261025_005', 64, 35, 'نَدْوَة'),
      ('l2u04_026', 65, 31, 'نَقْل'),
      ('bayna_textbook_v2u09_066', 66, 26, 'هاتِف'),
      ('bayna_textbook_v2u09_067', 67, 35, 'هَيْمَنَة'),
      ('bayna_textbook_v2u09_068', 68, 31, 'واسِع'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (r) => index9(r) && r["printed_glossary_position"] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 228);
      expect(ref['pdf_lesson_page'], pdf == 0 ? null : pdf);
      expect(ref['printed_lesson_page'], pdf == 0 ? null : pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    expect(
      words
          .singleWhere((word) => word.id == 'bayna_scan_v1_264')
          .bookReferences
          .where(index9),
      isEmpty,
    );
  });
}
