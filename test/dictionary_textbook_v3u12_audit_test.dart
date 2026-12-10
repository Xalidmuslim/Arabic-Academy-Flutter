import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index12(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 2 &&
    ref['chapter'] == 12 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 12 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 12);
    final refs = unit.expand((word) => word.bookReferences).where(index12);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(63, (i) => i + 1)));
    expect(unit.length, 96);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print02_restored_20261118_005', 1, 82, 'إِبْقَاءٌ'),
      ('editorial_daily_society_20261025_064', 2, 83, 'اِتِّفَاقٌ'),
      ('bayna_scan_v1_054', 3, 83, 'أَجْسَامٌ'),
      ('bayna_scan_v1_129', 4, 83, 'أَخْطَأَ / يُخْطِئُ'),
      ('bayna_scan_v1_131', 5, 82, 'إِخْفَاءٌ'),
      ('bayna_print09_13_restored_20261119_002', 6, 83, 'آذَى / يُؤْذِي'),
      ('bayna_scan_v1_448', 7, 83, 'أَعْصَابٌ'),
      ('bayna_scan_v1_465', 8, 82, 'أَعْمَقُ'),
      ('bayna_scan_v1_508', 9, null, 'أَفْرَجَ'),
      ('bayna_print56_20261207_018', 10, 82, 'اِمْتِنَاعٌ'),
      ('bayna_print30_20261206_006', 11, 82, 'إِمْدَادٌ'),
      ('editorial_emotional_20261025_001', 12, 83, 'اِنْفِعَالٌ'),
      ('bayna_textbook_v3u12_013', 13, 83, 'بَدَا / يَبْدُو'),
      ('l2u14_031', 14, 82, 'بَرَاءَةٌ'),
      ('bayna_textbook_v3u12_015', 15, 82, 'بَقَاءٌ'),
      ('bayna_textbook_v3u12_016', 16, 82, 'تَصَرَّفَ / يَتَصَرَّفُ'),
      ('bayna_textbook_v3u12_017', 17, 82, 'تَصَرُّفَاتٌ'),
      ('bayna_textbook_v3u12_018', 18, 83, 'تَعْقِيدٌ'),
      ('editorial_procedures_20261025_009', 19, 83, 'تَعْوِيضٌ'),
      ('bayna_textbook_v3u12_020', 20, 83, 'حَطَّمَ / يُحَطِّمُ'),
      ('bayna_textbook_v3u12_021', 21, 83, 'حَقَدَ / يَحْقِدُ'),
      ('l3u13_018', 22, 83, 'حَنَانٌ'),
      ('l1u6_029', 23, 82, 'خَطَأٌ'),
      ('bayna_textbook_v3u12_024', 24, 82, 'خَفْضٌ'),
      ('bayna_textbook_v3u12_025', 25, 83, 'خَلْوَةٌ'),
      ('editorial_time_20261026_085', 26, 82, 'دَوَامٌ'),
      ('editorial_verbs_learning_20261025_024', 27, 83, 'رَدَّ / يَرُدُّ'),
      ('bayna_textbook_v3u12_028', 28, 82, 'سَارَعَ / يُسَارِعُ'),
      ('l2u14_002', 29, 82, 'سَلَامَةٌ'),
      ('bayna_textbook_v3u12_030', 30, 82, 'سَوِيَّةٌ'),
      ('bayna_textbook_v3u12_031', 31, 82, 'شِجَارٌ'),
      ('bayna_textbook_v3u12_032', 32, 82, 'صَرَاحَةٌ'),
      ('bayna_textbook_v3u12_033', 33, 83, 'صَفَاءٌ'),
      ('bayna_textbook_v3u12_034', 34, 83, 'صَمَتَ / يَصْمُتُ'),
      ('editorial_verbs_social_20261025_054', 35, null, 'ظَنَّ / يَظُنُّ'),
      ('editorial_verbs_social_20261025_015', 36, 83, 'عَاتَبَ / يُعَاتِبُ'),
      ('bayna_textbook_v3u12_037', 37, null, 'عَقَدَ / يَعْقِدُ'),
      ('bayna_textbook_v3u12_038', 38, 82, 'عُنْفٌ'),
      ('bayna_textbook_v3u12_039', 39, 82, 'غَفَلَ / يَغْفُلُ'),
      ('editorial_verbs_nature_20261025_075', 40, 83, 'غَمَرَ / يَغْمُرُ'),
      ('bayna_textbook_v3u12_041', 41, 83, 'كَابَرَ / يُكَابِرُ'),
      ('bayna_textbook_v3u12_042', 42, 83, 'لَاقَى / يُلَاقِي'),
      ('editorial_time_20261026_003', 43, 83, 'لَحْظَةٌ'),
      ('bayna_textbook_v3u12_044', 44, 83, 'مُؤَثِّرٌ'),
      ('bayna_textbook_v3u12_045', 45, 83, 'مُؤْلِمٌ'),
      ('bayna_textbook_v3u12_046', 46, 82, 'مَحَبَّةٌ'),
      ('bayna_textbook_v3u12_047', 47, 83, 'مُخْطِئٌ'),
      ('bayna_textbook_v3u12_048', 48, 83, 'مَشْهَدٌ'),
      ('l4draft02_004', 49, 83, 'مَصْلَحَةٌ'),
      ('bayna_textbook_v3u12_050', 50, 83, 'مَظْلُومٌ'),
      ('ind_adjective_cognition_20261025_034', 51, 83, 'مَكْتُوبٌ'),
      ('l4u13_012', 52, 82, 'مُنَاقَشَةٌ'),
      ('bayna_textbook_v3u12_053', 53, 83, 'مُوَاجَهَةٌ'),
      ('bayna_textbook_v3u12_054', 54, 83, 'مَوْضِعٌ'),
      ('l4draft01_022', 55, 82, 'مَوْضُوعِيَّةٌ'),
      ('bayna_textbook_v3u12_056', 56, 83, 'مَيَّالٌ'),
      ('bayna_textbook_v3u12_057', 57, 82, 'نَاجِحٌ'),
      ('bayna_textbook_v3u12_058', 58, 82, 'نَفْسِيَّاتٌ'),
      ('bayna_textbook_v3u12_059', 59, 83, 'نَهْجٌ'),
      ('l1u11_022', 60, 82, 'هَدَأَ / يَهْدَأُ'),
      ('bayna_textbook_v3u12_061', 61, 83, 'وَبَّخَ / يُوَبِّخُ'),
      ('l2u04_048', 62, 83, 'وَجَّهَ / يُوَجِّهُ'),
      ('bayna_textbook_v3u12_063', 63, null, 'وَفَّقَ / يُوَفِّقُ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index12(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 384);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 184);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index12)).length, 63);
  });
}
