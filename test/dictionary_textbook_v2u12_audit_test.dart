import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index12(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 12 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 12 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 12);
    final refs = unit.expand((word) => word.bookReferences).where(index12);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(53, (i) => i + 1)));
    expect(unit.length, 81);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_061', 1, 109, 'أَجْنَبِيَّة'),
      ('editorial_verbs_social_20261025_034', 2, 96, 'اِحْتَرَمَ / يَحْتَرِمُ'),
      ('bayna_scan_v1_116', 3, 96, 'أَخْبَرَ / يُخْبِرُ'),
      ('l4draft07_032', 4, 109, 'اِسْتِعْمال'),
      ('l2u09_015', 5, 109, 'إِعْلام'),
      ('bayna_scan_v1_487', 6, 101, 'أَغْلَى'),
      ('bayna_textbook_v2u12_007', 7, 101, 'أَكْثَر'),
      ('bayna_print57_20261207_013', 8, 109, 'اِنْتِشار'),
      ('bayna_print33_20261206_016', 9, 101, 'أَنْصار'),
      ('bayna_print35_20261206_007', 10, 101, 'أَهَمُّ'),
      ('l2u10_027', 11, 101, 'أَهْمَلَ / يُهْمِلُ'),
      ('bayna_print35_20261206_008', 12, 105, 'أَهَمِّيَّة'),
      ('bayna_textbook_v2u12_013', 13, 109, 'بَثَّ / يَبُثُّ'),
      ('bayna_textbook_v2u12_014', 14, 101, 'بَقِيَّة'),
      ('bayna_textbook_v2u12_015', 15, 109, 'تَأْثِير'),
      ('l2u05_005', 16, 105, 'تَجْرِبَة'),
      ('bayna_textbook_v2u12_017', 17, 109, 'تَدْرِيس'),
      ('l3u03_018', 18, 109, 'تُراث'),
      ('bayna_textbook_v2u12_019', 19, null, 'تَمَّ / يَتِمُّ'),
      ('bayna_textbook_v2u12_020', 20, 109, 'تَمْزِيق'),
      ('l3u01_030', 21, 109, 'تَناقُض'),
      ('l2u13_013', 22, 101, 'ثَرْوَة'),
      ('bayna_textbook_v2u12_023', 23, 101, 'جادّ'),
      ('l2u14_009', 24, 109, 'جَرِيمَة'),
      ('bayna_textbook_v2u12_025', 25, 101, 'جَيْش'),
      ('editorial_verbs_learning_20261025_026', 26, 96, 'حاوَرَ / يُحاوِرُ'),
      ('l3u01_025', 27, 96, 'حِكْمَة'),
      ('l1u2_014', 28, 96, 'الْخال'),
      ('l2u12_014', 29, 109, 'سُلُوك'),
      ('l2u12_002', 30, 101, 'شابّ'),
      ('l3u16_008', 31, 96, 'شُعُور'),
      ('bayna_textbook_v2u12_032', 32, 101, 'شُيُوخ'),
      ('bayna_textbook_v2u12_033', 33, 96, 'ضَرَّ / يَضُرُّ'),
      ('bayna_textbook_v2u12_034', 34, 109, 'عالٍ (الْعالي)'),
      ('bayna_textbook_v2u12_035', 35, 101, 'عَطاء'),
      ('bayna_textbook_v2u12_036', 36, 101, 'غَزْوَة'),
      ('l2u06_015', 37, 101, 'قاضٍ (الْقاضي)'),
      ('bayna_textbook_v2u12_038', 38, 109, 'قَلَّدَ / يُقَلِّدُ'),
      ('bayna_textbook_v2u12_039', 39, 101, 'قِيادَة'),
      ('bayna_textbook_v2u12_040', 40, 109, 'كَلَّفَ / يُكَلِّفُ'),
      ('bayna_textbook_v2u12_041', 41, 109, 'لَعَلَّ'),
      ('bayna_textbook_v2u12_042', 42, 109, 'مُحارَبَة'),
      ('bayna_textbook_v2u12_043', 43, 109, 'مَحَلِّيَّة'),
      ('l3u02_003', 44, null, 'مُراهِق'),
      ('l4draft02_026', 45, null, 'مُشارَكَة'),
      ('editorial_daily_society_20261025_055', 46, 96, 'مُعامَلَة'),
      ('l3u03_004', 47, 101, 'مُهاجِر'),
      ('l3u04_011', 48, 105, 'مَوْضُوع'),
      ('l2u05_040', 49, 96, 'نَسِيَ / يَنْسَى'),
      ('l3u11_025', 50, 105, 'نَصائِح'),
      ('bayna_textbook_v2u12_051', 51, 96, 'نَفَعَ / يَنْفَعُ'),
      ('l2u12_030', 52, 109, 'واجَهَ / يُواجِهُ'),
      ('bayna_textbook_v2u12_053', 53, 101, 'وَلَّى / يُوَلِّي'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index12(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 228);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    final verb = words.singleWhere((w) => w.id == 'bayna_scan_20261114_001');
    expect(verb.bookReferences.any(index12), isFalse);
    expect(unit.where((word) => word.bookReferences.any(index12)).length, 53);
  });
}
