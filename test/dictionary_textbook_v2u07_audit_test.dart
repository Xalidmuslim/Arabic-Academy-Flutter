import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index7(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 1 &&
    ref['chapter'] == 7 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level two Arabic language index preserves verified forms and IDs', () {
    final m = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (m['files'] as List)
          .cast<String>()
          .map((p) => File(p).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 7);
    final refs = unit.expand((word) => word.bookReferences).where(index7);
    expect(
      refs.map((ref) => ref['printed_glossary_position']),
      unorderedEquals(List.generate(53, (i) => i + 1)),
    );
    expect(unit.length, 82);
    expect(unit.where((word) => word.bookReferences.any(index7)).length, 52);
    expect(
      unit.where((word) => word.id == 'bayna_textbook_v2u07_043').length,
      1,
    );
    for (final (id, pos, pdf, headword) in [
      ('l2u09_011', 1, 187, 'اِتِّصَال'),
      ('l2u09_027', 2, 179, 'أَثَّرَ / يُؤَثِّرُ'),
      ('bayna_scan_v1_127', 3, 179, 'أُخْرَى'),
      ('bayna_scan_v1_142', 4, 183, 'أَخِير'),
      ('l2u09_018', 5, 174, 'إِذَاعَة'),
      ('bayna_scan_v1_189', 6, 183, 'أُرْدِيَّة (الْأُرْدِيَّة)'),
      ('bayna_print44_20261207_002', 7, 187, 'اِزْدَهَرَ / يَزْدَهِرُ'),
      ('bayna_scan_v1_240', 8, 187, 'أَسَاس'),
      ('bayna_scan_v1_244', 9, 179, 'أَسَالِيب'),
      ('bayna_textbook_v2u07_010', 10, 179, 'إِسْبَانِيَّة'),
      ('bayna_print46_20261207_002', 11, 187, 'اِسْتِعْمَار'),
      ('l1u5_027', 12, 180, 'أَضَافَ / يُضِيفُ'),
      ('editorial_verbs_social_20261025_077', 13, 179, 'أَقْرَضَ / يُقْرِضُ'),
      ('l2u05_035', 14, 174, 'اِلْتَحَقَ / يَلْتَحِقُ'),
      ('l3u11_021', 15, 179, 'أَلْفَاظ'),
      ('l2u07_028', 16, 179, 'بَلَاغَة'),
      ('bayna_textbook_v2u07_017', 17, 187, 'تَامّ'),
      ('bayna_textbook_v2u07_018', 18, 174, 'تَدْرِيبَات صَوْتِيَّة'),
      ('l2u07_022', 19, 174, 'تَرْجَمَة'),
      ('demo32', 20, 174, 'تَعَلَّمَ / يَتَعَلَّمُ'),
      ('l3u01_022', 21, 179, 'تَفْسِير'),
      ('l1u7_025', 22, 179, 'جَاءَ / يَجِيءُ'),
      ('demo18', 23, 174, 'جَدِيدَة'),
      ('bayna_textbook_v2u07_024', 24, 174, 'جُزْء'),
      ('l2u13_007', 25, 179, 'جَزِيرَة'),
      ('bayna_textbook_v2u07_026', 26, 187, 'حَارَبَ / يُحَارِبُ'),
      ('l2u07_003', 27, 179, 'حَرْف'),
      ('l2u05_039', 28, 174, 'حَفِظَ / يَحْفَظُ'),
      ('bayna_textbook_v2u07_029', 29, 179, 'خَطَابَة'),
      ('bayna_textbook_v2u07_030', 30, 183, 'دِرَاسَات إِسْلَامِيَّة'),
      ('ind_adjective_cognition_20261025_031', 31, 187, 'رَسْمِيَّة'),
      ('bayna_textbook_v2u07_032', 32, 179, 'سَوَاحِلِيَّة'),
      ('l2u02_031', 33, 187, 'شَجَّعَ / يُشَجِّعُ'),
      ('l2u07_008', 34, 179, 'صَرْف'),
      ('bayna_textbook_v2u07_035', 35, 187, 'الْعَصْرُ الْعَبَّاسِيّ'),
      ('l1u6_023', 36, 187, 'عُصُور'),
      ('bayna_textbook_v1u5_029', 37, 183, 'عفوا'),
      ('bayna_textbook_v2u07_038', 38, 179, 'فَارِسِيَّة'),
      ('bayna_textbook_v2u07_039', 39, 179, 'فَصِيحَة'),
      ('bayna_textbook_v2u07_040', 40, 179, 'فِقْه'),
      ('bayna_textbook_v2u07_041', 41, 183, 'فِي أَمَانِ اللَّهِ'),
      ('bayna_textbook_v2u07_043', 42, 179, 'قَبَائِلُ'),
      ('bayna_textbook_v2u07_043', 43, 0, 'قَبيلَة'),
      ('bayna_textbook_v2u07_044', 44, 187, 'قَوِيَ / يَقْوَى'),
      ('bayna_textbook_v2u07_045', 45, 183, 'كُلِّيَّة الشّريعَة'),
      ('l2u07_002', 46, 187, 'لَهْجَة'),
      ('l4u16_019', 47, 179, 'مُشْتَرَك'),
      ('l2u07_019', 48, 179, 'مَعانٍ'),
      ('bayna_textbook_v2u07_049', 49, 187, 'مِلْيُون'),
      ('bayna_textbook_v2u07_050', 50, 183, 'نِداء'),
      ('bayna_textbook_v2u07_051', 51, 179, 'نَشَأَ / يَنْشَأُ'),
      ('l2u07_031', 52, 0, 'نطَق / يَنْطِقُ'),
      ('bayna_textbook_v2u07_053', 53, 187, 'هَجَرَ / يَهْجُرُ'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (r) => index7(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref['index'], 37 + pos);
      expect(ref['printed_glossary_position'], pos);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['printed_lesson_page'], pdf == 0 ? isNull : pdf - 28);
      expect(ref['pdf_lesson_page'], pdf == 0 ? isNull : pdf);
      expect(ref['printed_headword'], headword);
    }
  });
}
