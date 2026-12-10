import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index8(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 8 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 8 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 8);
    final refs = unit.expand((word) => word.bookReferences).where(index8);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(56, (i) => i + 1)));
    expect(unit.length, 88);
    for (final (id, pos, pdf, headword) in [
      ('l3u04_033', 1, 174, 'اِتَّبَعَ / يَتَّبِعُ'),
      ('bayna_scan_v1_148', 2, 174, 'أَدَامَ / يُدِيمُ'),
      ('bayna_scan_v1_168', 3, 175, 'أَذْكِيَاءُ'),
      (
        'editorial_verbs_social_20261025_046',
        4,
        175,
        'اِسْتَحْيَا / يَسْتَحْيِي',
      ),
      ('level1_topic1_035', 5, 175, 'أَشَارَ / يُشِيرُ'),
      ('l3u12_012', 6, 175, 'اعْتِذَارٌ'),
      ('bayna_textbook_v3u08_007', 7, null, 'أَلَّا'),
      ('bayna_print30_20261206_007', 8, 174, 'أَمَرَ / يَأْمُرُ'),
      ('bayna_print31_20261206_013', 9, 174, 'أَمِيرٌ'),
      ('bayna_print33_20261206_014', 10, 174, 'أَنْشَدَ / يُنْشِدُ'),
      ('bayna_print62_20261207_006', 11, null, 'اِهْتَدَى / يَهْتَدِي'),
      ('bayna_textbook_v3u08_012', 12, null, 'بَرَدَ'),
      ('editorial_verbs_home_20261025_021', 13, 175, 'بَكَى / يَبْكِي'),
      ('bayna_textbook_v3u08_014', 14, 175, 'تَفَاهَةٌ'),
      ('bayna_textbook_v3u08_015', 15, 174, 'تَمَالَكَ / يَتَمَالَكُ'),
      ('bayna_textbook_v3u08_016', 16, null, 'ثَنَى'),
      ('bayna_textbook_v3u08_017', 17, null, 'جَارِيَةٌ'),
      ('bayna_textbook_v3u08_018', 18, 175, 'جَمَاعَةٌ'),
      ('l2u11_018', 19, 174, 'جَنَّةٌ'),
      ('bayna_textbook_v3u08_020', 20, 175, 'جَوَادٌ'),
      ('bayna_textbook_v3u08_021', 21, 175, 'حَشَا / يَحْشُو'),
      ('editorial_verbs_nature_20261025_086', 22, null, 'حَفَرَ / يَحْفُرُ'),
      ('ind_noun_community_20261026_205', 23, 175, 'حُفْرَةٌ'),
      ('l2u02_030', 24, 175, 'خَسِرَ / يَخْسَرُ'),
      ('bayna_textbook_v3u08_025', 25, 175, 'خَلِيفَةٌ'),
      ('l2u06_035', 26, 175, 'رَبِحَ / يَرْبَحُ'),
      ('bayna_textbook_v3u08_027', 27, 175, 'رَضِيَ / يَرْضَى'),
      ('ind_noun_environment_20261026_010', 28, 175, 'سَحَابَةٌ'),
      ('bayna_textbook_v3u08_029', 29, null, 'سُلْطَانٌ'),
      ('bayna_textbook_v3u08_030', 30, 175, 'سُمٌّ'),
      ('bayna_textbook_v3u08_031', 31, 174, 'شَاكِرٌ'),
      ('bayna_textbook_v3u08_032', 32, null, 'شَأْنٌ'),
      ('bayna_textbook_v3u08_033', 33, 174, 'شُعَرَاءُ'),
      ('l1u5_032', 34, 174, 'شَكَرَ / يَشْكُرُ'),
      ('bayna_textbook_v3u08_035', 35, 174, 'صَابِرٌ'),
      ('ind_adjective_character_20261025_008', 36, 175, 'صَادِقٌ'),
      ('l1u6_018', 37, 174, 'صَبَرَ / يَصْبِرُ'),
      ('bayna_textbook_v3u08_038', 38, 174, 'طُرَفٌ'),
      ('bayna_textbook_v3u08_039', 39, 174, 'طُفَيْلِيٌّ'),
      ('bayna_textbook_v2u01_038', 40, null, 'ظَلَّ / يَظَلُّ'),
      ('bayna_textbook_v3u08_041', 41, 175, 'عَدَا / يَعْدُو'),
      ('bayna_textbook_v3u08_042', 42, 175, 'غَارِقٌ'),
      ('bayna_textbook_v3u08_043', 43, 174, 'غَاوِي'),
      ('bayna_textbook_v3u08_044', 44, null, 'غُرَبَاءُ'),
      ('bayna_textbook_v3u08_045', 45, 175, 'قَائِلٌ'),
      ('bayna_textbook_v3u08_046', 46, null, 'قَادِرٌ'),
      ('l1u12_011', 47, 175, 'قَدَمٌ'),
      ('ind_adjective_character_20261025_009', 48, 175, 'كَاذِبٌ'),
      ('bayna_textbook_v3u08_049', 49, 175, 'كِرَامٌ'),
      ('l3u10_011', 50, 175, 'كَلْبٌ'),
      ('bayna_textbook_v3u08_051', 51, 175, 'لِئَامٌ'),
      ('bayna_textbook_v3u08_052', 52, 175, 'مُؤْمِنٌ'),
      ('bayna_textbook_v3u08_053', 53, 174, 'مَدَائِحُ'),
      ('l2u03_019', 54, 175, 'نَفَقَةٌ'),
      ('bayna_textbook_v3u08_055', 55, 174, 'نَوَادِرُ'),
      ('bayna_textbook_v3u08_056', 56, 174, 'وَلِيمَةٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index8(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 174);
      expect(ref['pdf_glossary_page'], 201);
      expect(
        ref['printed_lesson_page'],
        pdf == null ? null : pdf - (pdf == 228 ? 27 : 26),
      );
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index8)).length, 56);
  });
}
