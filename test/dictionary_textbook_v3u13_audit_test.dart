import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index13(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 2 &&
    ref['chapter'] == 13 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 13 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 13);
    final refs = unit.expand((word) => word.bookReferences).where(index13);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(34, (i) => i + 1)));
    expect(unit.length, 64);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_015', 1, 108, 'أُبُوَّةٌ'),
      ('bayna_print03_restored_20261118_001', 2, 109, 'إِثْمٌ'),
      ('editorial_verbs_social_20261025_041', 3, 108, 'اِرْتَاحَ / يَرْتَاحُ'),
      ('editorial_verbs_learning_20261025_033', 4, 108, 'أَرْشَدَ / يُرْشِدُ'),
      ('bayna_print46_20261207_008', 5, 109, 'اِسْتِغْفَارٌ'),
      ('l2u12_008', 6, 109, 'اِسْتِقْلَالٌ'),
      ('editorial_verbs_social_20261025_090', 7, null, 'أَسَّسَ / يُؤَسِّسُ'),
      ('bayna_textbook_v3u13_008', 8, 108, 'أَشْرَكَ / يُشْرِكُ'),
      ('l3u15_024', 9, 108, 'اِعْتِدَالٌ'),
      ('bayna_print54_20261207_007', 10, 109, 'اِقْتَنَعَ / يَقْتَنِعُ'),
      ('bayna_print34_20261206_006', 11, null, 'أَنْكَرَ / يُنْكِرُ'),
      ('l2u11_002', 12, 108, 'إِيمَانٌ'),
      (
        'bayna_textbook_v3u13_013',
        13,
        null,
        'بَرَّ (بَرَّ بِوَالِدَيْهِ) / يَبَرُّ',
      ),
      ('bayna_textbook_v3u13_014', 14, 108, 'بُنُوَّةٌ'),
      ('bayna_textbook_v3u13_015', 15, 109, 'تَبَرَّأَ / يَتَبَرَّأُ'),
      ('bayna_textbook_v3u13_016', 16, null, 'تَجَاوَبَ / يَتَجَاوَبُ'),
      ('l4draft06_018', 17, 108, 'تَسْوِيَةٌ'),
      ('l2u03_017', 18, 109, 'تَعَاوُنٌ'),
      ('bayna_textbook_v3u13_019', 19, 108, 'تَعَدَّى / يَتَعَدَّى'),
      ('l3u16_009', 20, 109, 'تَفْكِيرٌ'),
      ('l3u09_019', 21, 109, 'تَقْوَى'),
      ('l3u09_020', 22, 108, 'تَوَاضُعٌ'),
      ('bayna_textbook_v3u13_023', 23, 109, 'جَحِيمٌ'),
      ('l1u6_014', 24, 108, 'جَزَى / يَجْزِي'),
      ('bayna_textbook_v3u13_025', 25, 108, 'جَلَاءٌ'),
      ('bayna_textbook_v3u13_026', 26, 109, 'حَانِيَةٌ'),
      ('bayna_textbook_v3u13_027', 27, 108, 'حَدَّدَ / يُحَدِّدُ'),
      ('editorial_verbs_learning_20261025_079', 28, 108, 'حَكَمَ / يَحْكُمُ'),
      ('bayna_textbook_v3u13_029', 29, 108, 'حَكِيمٌ'),
      ('bayna_textbook_v3u13_030', 30, 108, 'خَالِصَةٌ'),
      ('bayna_textbook_v3u13_031', 31, 108, 'خَالِقٌ'),
      ('bayna_textbook_v3u13_032', 32, 108, 'خَلَقَ / يَخْلُقُ'),
      ('l3u07_007', 33, 108, 'رُؤْيَا'),
      ('bayna_textbook_v3u13_034', 34, 108, 'رَائِعٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index13(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 385);
      expect(ref['pdf_glossary_page'], 201);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 184);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index13)).length, 34);
  });
}
