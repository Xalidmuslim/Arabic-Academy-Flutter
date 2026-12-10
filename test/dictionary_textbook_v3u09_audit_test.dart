import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index9(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 2 &&
    ref['chapter'] == 9 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 9 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 9);
    final refs = unit.expand((word) => word.bookReferences).where(index9);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(52, (i) => i + 1)));
    expect(unit.length, 80);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_080', 1, 23, 'أَحْرَارٌ'),
      ('bayna_scan_v1_096', 2, null, 'أَحَقُّ'),
      ('l3u09_024', 3, 22, 'إِخَاءٌ'),
      ('l4draft01_035', 4, 22, 'اِسْتِثْنَاءٌ'),
      ('bayna_print45_20261207_008', 5, 23, 'اِسْتَرْضَى / يَسْتَرْضِي'),
      ('bayna_print45_20261207_009', 6, 23, 'اِسْتَعْبَدَ / يَسْتَعْبِدُ'),
      ('bayna_scan_v1_330', 7, 23, 'أَشْفَقَ / يُشْفِقُ'),
      ('bayna_scan_v1_445', 8, null, 'أَعَزُّ'),
      ('bayna_print53_20261207_009', 9, null, 'اِقْتَدَى / يَقْتَدِي'),
      ('bayna_print53_20261207_013', 10, null, 'اِقْتَصَّ / يَقْتَصُّ'),
      ('bayna_scan_v1_554', 11, 22, 'أَقْطَارٌ'),
      ('bayna_print32_20261206_009', 12, 23, 'أَنَّبَ / يُؤَنِّبُ'),
      ('bayna_textbook_v3u09_013', 13, 23, 'بِحَضْرَةِ'),
      ('bayna_textbook_v3u09_014', 14, 23, 'تَأْنِيبٌ'),
      ('l3u16_030', 15, 23, 'تَذَكَّرَ / يَتَذَكَّرُ'),
      ('editorial_verbs_nature_20261025_016', 16, 23, 'الْتَفَتَ'),
      ('bayna_textbook_v3u09_017', 17, 22, 'تَكَالِيفُ'),
      ('l2u08_013', 18, 23, 'تَكْرِيمٌ'),
      ('bayna_textbook_v3u09_019', 19, 23, 'تَكْنِيَةٌ'),
      ('l4draft06_021', 20, 23, 'تَنْفِيذٌ'),
      ('bayna_textbook_v3u09_021', 21, null, 'جَاوَرَ / يُجَاوِرُ'),
      ('bayna_textbook_v3u09_022', 22, 22, 'حَدٌّ'),
      ('bayna_textbook_v3u09_023', 23, 23, 'حَزِينٌ'),
      ('bayna_textbook_v3u09_024', 24, 23, 'خَشْيَةٌ'),
      ('l4u10_008', 25, 23, 'خَصْمٌ'),
      ('bayna_textbook_v3u09_026', 26, null, 'دُرَّةٌ'),
      ('editorial_textiles_20261025_039', 27, null, 'زِيٌّ'),
      ('bayna_textbook_v3u09_028', 28, null, 'سَادَ / يَسُودُ'),
      ('bayna_textbook_v3u09_029', 29, null, 'سَرَاوِيلُ'),
      ('bayna_textbook_v3u09_030', 30, 22, 'سَرَقَ / يَسْرِقُ'),
      ('l1u12_014', 31, 22, 'شَرِيفٌ'),
      ('bayna_textbook_v3u09_032', 32, 22, 'شَفَعَ / يَشْفَعُ'),
      ('bayna_textbook_v3u09_033', 33, 23, 'ضَالٌّ'),
      ('bayna_textbook_v3u09_034', 34, 23, 'ضَرْبٌ'),
      ('bayna_textbook_v3u09_035', 35, 22, 'طَبَّقَ / يُطَبِّقُ'),
      ('l3u09_029', 36, 23, 'ظَلَمَ / يَظْلِمُ'),
      ('bayna_textbook_v3u09_037', 37, null, 'غَزَا / يَغْزُو'),
      ('editorial_verbs_social_20261025_044', 38, 22, 'غَضِبَ / يَغْضَبُ'),
      ('bayna_textbook_v3u09_039', 39, 23, 'فَرْقٌ'),
      ('editorial_verbs_social_20261025_059', 40, 22, 'قَرَّرَ / يُقَرِّرُ'),
      ('bayna_textbook_v3u09_041', 41, 23, 'قِصَاصٌ'),
      ('bayna_textbook_v3u09_042', 42, 23, 'كَنَّى / يُكَنِّي'),
      ('bayna_textbook_v3u09_043', 43, 22, 'مَبَادِئُ'),
      ('l4draft02_001', 44, 22, 'مَبْدَأٌ'),
      ('bayna_textbook_v3u09_045', 45, 23, 'مُتَأَلِّمٌ'),
      ('ind_adjective_character_20261025_013', 46, 23, 'مُخْلِصٌ'),
      ('bayna_textbook_v3u09_047', 47, 23, 'مُعْتَدًى عَلَيْهِ'),
      ('bayna_textbook_v3u09_048', 48, 23, 'مُعْتَمِدًا'),
      ('bayna_textbook_v3u09_049', 49, 22, 'مُوَحَّدٌ'),
      ('ind_adjective_cognition_20261025_063', 50, 22, 'نَظَرِيٌّ'),
      ('bayna_textbook_v3u09_051', 51, 23, 'هَلَّا'),
      ('bayna_textbook_v3u09_052', 52, 23, 'وَضِيعٌ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index9(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 384);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 184);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index9)).length, 52);
  });
}
