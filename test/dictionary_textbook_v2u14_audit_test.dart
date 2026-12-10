import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index14(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 14 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 14 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 14);
    final refs = unit.expand((word) => word.bookReferences).where(index14);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(60, (i) => i + 1)));
    expect(unit.length, 90);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_023', 1, 157, 'أَثارَ / يُثِيرُ'),
      ('bayna_scan_v1_114', 2, 144, 'أَخافَ / يُخِيفُ'),
      ('bayna_print43_20261207_010', 3, 153, 'اِرْتَكَبَ / يَرْتَكِبُ'),
      ('l3u06_020', 4, 157, 'اِسْتِقْرار'),
      ('bayna_scan_v1_407', 5, null, 'أَطْلَقَ / يُطْلِقُ'),
      ('bayna_print51_20261207_003', 6, 144, 'اِطْمِئْنان'),
      ('l2u14_001', 7, 149, 'أَمْن'),
      ('bayna_print37_20261206_004', 8, 157, 'أَوْقَفَ / يُوقِفُ'),
      ('bayna_print38_20261206_008', 9, 153, 'أَيَّدَ / يُؤَيِّدُ'),
      ('bayna_textbook_v2u14_010', 10, 153, 'بال'),
      ('l2u05_028', 11, 149, 'بَحَثَ / يَبْحَثُ'),
      ('l4draft07_027', 12, 157, 'بِناء'),
      ('l3u01_026', 13, 149, 'تارِيخ'),
      ('l2u14_021', 14, 149, 'تَحْقِيق'),
      ('l2u02_039', 15, 153, 'تَعاوَنَ / يَتَعاوَنُ'),
      ('bayna_textbook_v2u14_016', 16, 149, 'تَمَتَّعَ / يَتَمَتَّعُ'),
      ('bayna_textbook_v2u14_017', 17, null, 'تَوَجَّهَ / يَتَوَجَّهُ'),
      ('bayna_textbook_v2u14_018', 18, 157, 'تَوَفَّرَ / يَتَوَفَّرُ'),
      ('l2u04_045', 19, 157, 'تَوَقَّفَ / يَتَوَقَّفُ'),
      ('bayna_textbook_v2u14_020', 20, 144, 'جُناة'),
      ('l1u5_036', 21, 153, 'جُوع'),
      ('l2u14_013', 22, 144, 'حادِث'),
      ('l2u09_006', 23, 153, 'حُدُود'),
      ('l3u01_011', 24, 153, 'حِفْظ'),
      ('l2u14_023', 25, 153, 'حِمايَة'),
      ('l2u13_001', 26, 157, 'خَرِيطَة'),
      ('bayna_textbook_v2u14_027', 27, 149, 'خَصَّ / يَخُصُّ'),
      ('l2u14_003', 28, 144, 'خَوْف'),
      ('bayna_textbook_v2u14_029', 29, 149, 'ذاقَ / يَذُوقُ'),
      ('bayna_textbook_v2u14_030', 30, 153, 'سَجَنَ / يَسْجُنُ'),
      ('bayna_textbook_v2u14_031', 31, 144, 'سَرِقَة'),
      ('l2u14_008', 32, 144, 'شُرْطَة'),
      ('bayna_textbook_v2u14_033', 33, 157, 'شَقِيّ'),
      ('l2u13_016', 34, 157, 'صِناعَة'),
      ('l3u04_009', 35, 149, 'ضَعِيفَة'),
      ('l2u12_017', 36, 157, 'طاقات'),
      ('l2u01_022', 37, 144, 'عَدْوَى'),
      ('bayna_textbook_v2u14_038', 38, 149, 'عُصْبَةُ الْأُمَمِ'),
      ('bayna_textbook_v2u14_039', 39, 153, 'عِقاب'),
      ('l2u14_017', 40, 149, 'عُقُوبات'),
      ('bayna_textbook_v2u14_041', 41, 157, 'عَمَلِيَّة'),
      ('editorial_daily_food_20261025_066', 42, 157, 'غِذاء'),
      ('bayna_textbook_v2u14_043', 43, 144, 'قَبَضَ / يَقْبِضُ'),
      ('l2u03_024', 44, 149, 'قَرارات'),
      ('l2u14_014', 45, null, 'قَضِيَّة'),
      ('l2u14_005', 46, 154, 'قَوانِين'),
      ('bayna_textbook_v2u14_047', 47, 157, 'كَثُرَ / يَكْثُرُ'),
      ('l2u14_010', 48, 153, 'مُجْرِم'),
      ('bayna_textbook_v2u14_049', 49, 149, 'مَجْلِسُ الْأَمْنِ'),
      ('bayna_textbook_v2u14_050', 50, 149, 'مُحاوَلات'),
      ('l2u06_018', 51, 157, 'مَشارِيع'),
      ('l2u04_019', 52, 144, 'مَصْرِف'),
      ('ind_adjective_character_20261025_053', 53, 157, 'مُطْمَئِنّ'),
      ('bayna_textbook_v2u14_054', 54, 149, 'مُعْتَدِيَة'),
      ('l4draft01_029', 55, 144, 'مُقارَنَة'),
      ('bayna_textbook_v2u14_056', 56, 157, 'نَشِطَ / يَنْشَطُ'),
      ('bayna_textbook_v2u06_063', 57, 157, 'نِعَم'),
      ('editorial_verbs_social_20261025_094', 58, 149, 'نَفَّذَ / يُنَفِّذُ'),
      ('bayna_textbook_v2u14_059', 59, 144, 'نَهار'),
      ('bayna_textbook_v2u14_060', 60, 149, 'هَيْمَنَ / يُهَيْمِنُ'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index14(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 435);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index14)).length, 60);
    final safety = unit.singleWhere((w) => w.id == 'l2u14_002');
    expect(safety.bookReferences.any(index14), isFalse);
    final stable = unit.singleWhere((w) => w.id == 'l3u06_020');
    expect(
      stable.bookReferences.any(
        (ref) => ref['book'] == 3 && ref['chapter'] == 6,
      ),
      isTrue,
    );
  });
}
