import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index10(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 2 &&
    ref['chapter'] == 10 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 10 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 10);
    final refs = unit.expand((word) => word.bookReferences).where(index10);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(54, (i) => i + 1)));
    expect(unit.length, 81);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_044', 1, null, 'أَجْبَرَ / يُجْبِرُ'),
      ('l2u11_025', 2, 43, 'إِحْسَانٌ'),
      ('bayna_scan_v1_104', 3, 42, 'أَحْمَالٌ'),
      ('l3u07_011', 4, 43, 'إِرْهَاقٌ'),
      ('l1u3_030', 5, 42, 'اِسْتَأْجَرَ / يَسْتَأْجِرُ'),
      ('l2u01_010', 6, 43, 'إِصَابَةٌ'),
      ('l3u10_026', 7, 42, 'أَطْعَمَ / يُطْعِمُ'),
      ('bayna_textbook_v3u10_008', 8, 42, 'أَلْزَمَ / يُلْزِمُ'),
      ('bayna_scan_20261114_007', 9, 43, 'إِمَامٌ'),
      ('bayna_print34_20261206_002', 10, null, 'إِنْفَاقٌ'),
      ('bayna_textbook_v3u10_011', 11, 43, 'أَوْقَافٌ'),
      ('l3u14_005', 12, 42, 'بِئْرٌ'),
      ('ind_noun_environment_20261026_112', 13, null, 'بُسْتَانٌ'),
      ('bayna_textbook_v3u10_014', 14, 43, 'بَعِيرٌ'),
      ('bayna_textbook_v3u10_015', 15, 42, 'بَهَائِمُ'),
      ('bayna_textbook_v3u10_016', 16, 43, 'بَهِيمَةٌ'),
      ('bayna_textbook_v3u10_017', 17, null, 'تَحْرِيشٌ'),
      ('bayna_textbook_v3u10_018', 18, 42, 'تَحْمِيلٌ'),
      ('bayna_textbook_v3u10_019', 19, 42, 'ثَرًى'),
      ('bayna_textbook_v3u10_020', 20, 43, 'حَنَّ / يَحِنُّ'),
      ('bayna_textbook_v3u10_021', 21, 42, 'خَصَائِصُ'),
      ('bayna_textbook_v3u10_022', 22, 42, 'خُفٌّ'),
      ('bayna_textbook_v3u10_023', 23, 43, 'ذَرَفَ / يَذْرِفُ'),
      ('editorial_verbs_learning_20261025_068', 24, 42, 'رَبَطَ / يَرْبُطُ'),
      ('l2u03_014', 25, 42, 'رَحْمَةٌ'),
      ('editorial_agriculture_20261026_070', 26, 43, 'رَعْيٌ'),
      ('bayna_textbook_v3u10_027', 27, null, 'رَقِيَ / يَرْقَى'),
      ('bayna_textbook_v3u10_028', 28, 42, 'رُكُوبٌ'),
      ('bayna_textbook_v3u10_029', 29, 42, 'سَاحَاتٌ'),
      ('bayna_textbook_v3u10_030', 30, 42, 'سَاقَ / يَسُوقُ'),
      ('bayna_textbook_v3u10_031', 31, 42, 'سَخَّرَ / يُسَخِّرُ'),
      ('bayna_textbook_v3u10_032', 32, 43, 'شَاةٌ'),
      ('l3u11_028', 33, 42, 'ضَرَبَ / يَضْرِبُ'),
      ('l4u10_011', 34, 42, 'ضَمَانٌ'),
      ('bayna_textbook_v3u10_035', 35, 42, 'طَبَائِعُ'),
      ('bayna_textbook_v3u10_036', 36, 43, 'عَاجِزٌ'),
      ('bayna_textbook_v3u10_037', 37, 222, 'عَبَثٌ'),
      ('bayna_textbook_v3u10_038', 38, 43, 'عُصْفُورٌ'),
      ('l3u10_020', 39, 42, 'عَطَشٌ'),
      ('l2u11_032', 40, 42, 'غَفَرَ / يَغْفِرُ'),
      ('ind_noun_health_20261025_076', 41, 42, 'كَبِدٌ'),
      ('bayna_textbook_v3u10_042', 42, 43, 'لَعَنَ / يَلْعَنُ'),
      ('bayna_textbook_v3u10_043', 43, 42, 'لَهَثَ / يَلْهَثُ'),
      ('bayna_textbook_v3u10_044', 44, 42, 'مَالِكٌ'),
      ('l2u10_021', 45, 43, 'مَسَحَ / يَمْسَحُ'),
      ('editorial_verbs_nature_20261025_002', 46, 42, 'مَشَى / يَمْشِي'),
      ('editorial_culinary_20261026_007', 47, null, 'مِقْدَارٌ'),
      ('editorial_verbs_home_20261025_045', 48, 42, 'مَلَأَ / يَمْلَأُ'),
      ('bayna_textbook_v3u10_049', 49, 43, 'نَصِيبٌ'),
      ('bayna_textbook_v3u10_050', 50, 43, 'نَمْلٌ'),
      ('bayna_textbook_v3u10_051', 51, 43, 'نَهَى / يَنْهَى'),
      ('bayna_textbook_v3u10_052', 52, 42, 'هِرَّةٌ'),
      ('bayna_textbook_v3u10_053', 53, 42, 'وَاقِفٌ'),
      ('bayna_textbook_v3u10_054', 54, 43, 'وَسَمَ / يَسِمُ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index10(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 384);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 184);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index10)).length, 54);
  });
}
