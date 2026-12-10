import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index15(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 15 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 15 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 15);
    final refs = unit.expand((word) => word.bookReferences).where(index15);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(52, (i) => i + 1)));
    expect(unit.length, 84);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print01_restored_20261118_005', 1, 175, 'آبار'),
      ('bayna_scan_v1_081', 2, 175, 'إِحْراق'),
      ('bayna_scan_v1_130', 3, 183, 'أَخْطار'),
      ('l2u09_004', 4, 170, 'أَرْض'),
      ('l4draft04_034', 5, 183, 'أَزْمَة'),
      ('l2u16_024', 6, 183, 'اِسْتِهْلاك'),
      ('l3u15_023', 7, 183, 'إِسْراف'),
      ('bayna_scan_v1_314', 8, 183, 'أَشْجار'),
      ('bayna_scan_v1_462', 9, 183, 'أَعْمال'),
      ('l1u15_019', 10, 176, 'اِلْتِهاب'),
      ('editorial_verbs_home_20261025_077', 11, 179, 'أَلْقَى / يُلْقِي'),
      ('bayna_print61_20261207_004', 12, 179, 'اِنْقَرَضَ / يَنْقَرِضُ'),
      ('bayna_print34_20261206_009', 13, 175, 'أَنْهار'),
      ('bayna_print38_20261206_012', 14, 179, 'إِيقاف'),
      ('l1u10_019', 15, 175, 'بِحار'),
      ('l3u01_014', 16, 183, 'بَيان'),
      ('l2u15_003', 17, 175, 'تُرْبَة'),
      ('l2u15_024', 18, 179, 'تَصَحُّر'),
      ('bayna_textbook_v2u15_019', 19, 179, 'جَوْلَة'),
      ('bayna_textbook_v2u09_023', 20, 183, 'حُرُوب'),
      ('l2u15_031', 21, 179, 'حَمَى / يَحْمِي'),
      ('bayna_textbook_v2u15_022', 22, 187, 'حَوَّلَ'),
      ('bayna_textbook_v2u15_023', 23, 170, 'حَيَّرَ / يُحَيِّرُ'),
      ('editorial_verbs_social_20261025_040', 24, 170, 'خافَ / يَخافُ'),
      ('ind_adjective_context_20261025_037', 25, 179, 'خالِيَة'),
      ('editorial_verbs_nature_20261025_087', 26, 170, 'دَفَنَ / يَدْفِنُ'),
      ('bayna_textbook_v2u15_027', 27, 170, 'ذَكَرَ / يَذْكُرُ'),
      ('ind_noun_health_20261025_056', 28, 175, 'رِئَة'),
      ('l2u10_014', 29, 175, 'رائِحَة'),
      ('l2u06_032', 30, 179, 'زَرَعَ / يَزْرَعُ'),
      ('bayna_textbook_v2u15_031', 31, 170, 'سَرَطان'),
      ('bayna_textbook_v2u15_032', 32, 175, 'سَمْع'),
      ('ind_noun_health_20261025_058', 33, null, 'شِرْيان'),
      ('l4u15_012', 34, 175, 'الصَّرْفُ الصِّحِّيُّ'),
      ('l4u15_012', 35, null, 'صَرْفٌ صِحِّيٌّ'),
      ('ind_adjective_context_20261025_092', 36, 170, 'صِناعِيَّة'),
      ('l3u14_022', 37, 175, 'عَذْب'),
      ('semantic_polysemy_20261025_001', 38, 175, 'عُيُون'),
      ('bayna_textbook_v2u15_039', 39, 183, 'غَرَسَ / يَغْرِسُ'),
      ('l4u12_011', 40, 179, 'فَسَاد'),
      ('l2u04_017', 41, 183, 'مُؤَسَّسَات'),
      ('bayna_textbook_v2u15_042', 42, 170, 'مَاتَ / يَمُوتُ'),
      ('ind_noun_community_20261026_020', 43, 183, 'مُحَافَظَة'),
      ('bayna_textbook_v2u15_044', 44, 170, 'مَدْفُونَة'),
      ('l3u13_011', 45, 183, 'مُرَاقَبَة'),
      ('bayna_textbook_v2u15_046', 46, 179, 'مَسْرُور'),
      ('ind_adjective_context_20261025_192', 47, 170, 'مُصَاب'),
      ('l2u13_022', 48, 179, 'مُنَظَّمَة'),
      ('bayna_textbook_v2u15_049', 49, 175, 'مَوْت'),
      ('l1u5_013', 50, 183, 'مِيَاه'),
      ('l3u11_015', 51, 179, 'نَادِرَة'),
      ('bayna_textbook_v2u15_052', 52, 175, 'نَبَات'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index15(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 435);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index15)).length, 51);
    final consumption = unit.singleWhere((w) => w.id == 'l2u16_024');
    expect(
      consumption.bookReferences.any(
        (ref) => ref['book'] == 2 && ref['chapter'] == 16,
      ),
      isTrue,
    );
    expect(
      unit.singleWhere((w) => w.id == 'l2u15_004').bookReferences.any(index15),
      isFalse,
    );
  });
}
