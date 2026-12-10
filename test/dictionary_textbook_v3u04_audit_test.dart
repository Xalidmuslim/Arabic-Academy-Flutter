import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index4(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 4 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 4 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 4);
    final refs = unit.expand((word) => word.bookReferences).where(index4);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(48, (i) => i + 1)));
    expect(unit.length, 78);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_009', 1, 88, 'أَبَى / يَأْبَى'),
      ('l3u04_022', 2, 88, 'اتِّبَاعٌ'),
      ('editorial_verbs_learning_20261025_089', 3, 89, 'أَتْقَنَ / يُتْقِنُ'),
      ('bayna_scan_v1_059', 4, 88, 'أَجْمَعَ / يُجْمِعُ'),
      ('bayna_print52_20261207_011', 5, 89, 'اغْتَنَمَ / يَغْتَنِمُ'),
      ('bayna_scan_v1_519', 6, 88, 'أَفْعَالٌ'),
      ('bayna_scan_v1_568', 7, 88, 'أَقْوَالٌ'),
      ('l3u15_029', 8, 89, 'أَوْصَى / يُوصِي'),
      ('l3u13_003', 9, 89, 'الْبِرُّ'),
      ('bayna_textbook_v3u04_010', 10, 89, 'بَعْثٌ'),
      ('l2u04_046', 11, 89, 'بَنَى / يَبْنِي'),
      ('l3u04_030', 12, 88, 'تَثَبُّتٌ'),
      ('l4independent_20261025_b_010', 13, 89, 'تَحَرَّى / يَتَحَرَّى'),
      ('l4draft03_033', 14, 88, 'تَدْقِيقٌ'),
      ('editorial_daily_education_20261025_036', 15, 88, 'تَدْوِينٌ'),
      ('l4draft06_001', 16, 88, 'تَشْرِيعٌ'),
      ('bayna_textbook_v3u04_017', 17, 89, 'الْجَرْحُ وَالتَّعْدِيلُ (عِلْمٌ)'),
      ('bayna_textbook_v3u04_018', 18, 88, 'حَرُمَ / يَحْرُم'),
      ('editorial_daily_food_20261025_053', 19, 89, 'حَلَاوَةٌ'),
      ('bayna_textbook_v3u04_020', 20, 89, 'حَوَى / يَحْوِي'),
      ('bayna_textbook_v3u04_021', 21, 89, 'دَاءٌ'),
      ('l3u10_001', 22, 89, 'رِفْقٌ'),
      ('l3u04_005', 23, 89, 'رِوَايَةٌ'),
      ('bayna_textbook_v3u04_024', 24, 89, 'رُوحٌ'),
      ('ind_adjective_cognition_20261025_006', 25, 89, 'شَامِلٌ'),
      ('bayna_textbook_v3u04_026', 26, 89, 'شَدّ / يَشُدُّ'),
      ('bayna_textbook_v3u04_027', 27, 89, 'شَرٌّ'),
      ('bayna_textbook_v3u04_028', 28, 89, 'شُغْلٌ'),
      ('bayna_textbook_v3u04_029', 29, 88, 'شَكٌّ'),
      ('bayna_textbook_v2u03_042', 30, 89, 'عَاشَ / يَعِيشُ'),
      ('bayna_textbook_v3u04_031', 31, 89, 'عِبَادٌ'),
      ('bayna_textbook_v3u04_032', 32, 88, 'عَصَى'),
      ('l2u02_004', 33, 89, 'فَرَاغٌ'),
      ('bayna_textbook_v3u04_034', 34, 89, 'قَذَفَ / يَقْذِفُ'),
      ('bayna_textbook_v3u04_035', 35, 89, 'كَذَبَ / يَكْذِبُ'),
      ('bayna_textbook_v3u04_036', 36, 89, 'كَذَّابٌ'),
      ('editorial_verbs_social_20261025_049', 37, 89, 'كَرِهَ / يَكْرَهُ'),
      ('bayna_textbook_v3u04_038', 38, null, 'مُبْتَدِعَةٌ'),
      ('bayna_textbook_v3u04_039', 39, 88, 'مُبَيِّنَةٌ'),
      ('l2u14_024', 40, 88, 'مُخَالَفَةٌ'),
      ('l2u05_014', 41, 89, 'مَنْهَجٌ'),
      ('editorial_verbs_learning_20261025_067', 42, 89, 'مَيَّزَ / يُمَيِّزُ'),
      ('bayna_textbook_v3u04_043', 43, 89, 'نَظِيرٌ'),
      ('editorial_verbs_home_20261025_065', 44, 88, 'نَقَلَ / يَنْقُلُ'),
      ('bayna_textbook_v3u04_045', 45, 89, 'نَوَاحٍ'),
      ('bayna_textbook_v3u04_046', 46, 89, 'هَدَى / يَهْدِي'),
      ('bayna_textbook_v3u04_047', 47, 89, 'هَرَمٌ'),
      ('l2u11_011', 48, 88, 'وَحْي'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index4(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 173);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index4)).length, 48);
  });
}
