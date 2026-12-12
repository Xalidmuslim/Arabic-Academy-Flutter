import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 15 keeps the original cards and printed order', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 15);
    expect(unit.length, 57);
    final expected = [
      ('bayna_scan_v1_214', 'الأَزْمِنَة'),
      ('bayna_print44_20261207_014', 'الاسْتِخْدَام'),
      ('l4draft04_020', 'اسْتِنْزَاف'),
      ('bayna_print30_20261206_013', 'الأَمْطَار'),
      ('bayna_textbook_v4u15_005', 'تَعَرَّضَ / تَتَعَرَّضُ'),
      ('bayna_textbook_v4u15_006', 'تَفْجِير'),
      ('bayna_textbook_v4u15_007', 'تُلْحِقُ'),
      ('bayna_textbook_v4u15_008', 'ثَوْرَة'),
      ('bayna_textbook_v4u15_009', 'جَوْفِيَّة'),
      ('bayna_textbook_v4u15_010', 'حَالَ / يَحُولُ'),
      ('bayna_textbook_v4u15_011', 'حَشَرِيّ'),
      ('bayna_textbook_v4u15_012', 'حَيِيَ / نَحْيَا'),
      ('bayna_textbook_v4u15_013', 'خَتَمَ / نَخْتِمُ'),
      ('l3u14_026', 'رِيّ'),
      ('l3u11_014', 'شَائِعَة'),
      ('bayna_textbook_v4u15_016', 'ضِيَاء'),
      ('ind_adjective_material_20261025_084', 'طَرِيّ'),
      ('l2u13_023', 'عُضْو'),
      ('editorial_time_20261026_012', 'عَقْد'),
      ('bayna_textbook_v4u15_020', 'عِمَاد'),
      ('bayna_textbook_v4u15_021', 'غَايَة'),
      ('bayna_textbook_v4u15_022', 'فَادِحَة'),
      ('bayna_textbook_v4u15_023', 'قُنْبُلَة'),
      ('bayna_textbook_v4u15_024', 'لَفْظَة'),
      ('editorial_verbs_home_20261025_079', 'لَمَسَ / يَلْمِسُ'),
      ('ind_noun_environment_20261026_117', 'مُبِيد'),
      ('bayna_textbook_v4u15_027', 'مُتَكَامِل'),
      ('bayna_textbook_v4u15_028', 'مُقَوِّمَات'),
      ('l4draft02_021', 'مَنْفَعَة'),
      ('l4draft04_019', 'مَوَارِد'),
      ('bayna_textbook_v4u15_031', 'مَوْزُون'),
      ('bayna_textbook_v4u15_032', 'هَدَّدَ / يُهَدِّدُ'),
    ];
    expect(unit.any((word) => word.id == 'l4u15_001'), isTrue);
    expect(unit.any((word) => word.id == 'editorial_verbs_social_20261025_100'), isFalse);
    expect(unit.singleWhere((word) => word.id == 'l3u14_026').arabic, 'رَيٌّ');
    expect(unit.any((word) => word.id == 'ind_noun_community_20261026_138'), isFalse);
    expect(unit.any((word) => word.id == 'l2u03_010'), isFalse);
    bool verified(Map<String, dynamic> ref) =>
        ref['source_type'] == 'print_textbook_index_position' &&
        ref['book'] == 4 &&
        ref['part'] == 2 &&
        ref['chapter'] == 15;
    final refs = unit.expand((word) => word.bookReferences).where(verified);
    expect(
      refs.map((r) => r['printed_glossary_position']),
      unorderedEquals(List.generate(expected.length, (i) => i + 1)),
    );
    for (var i = 0; i < expected.length; i++) {
      final (id, heading) = expected[i];
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(verified);
      expect(ref['printed_headword'], heading);
      expect(ref['index'], i + 26);
      expect(ref['printed_glossary_position'], i + 1);
      expect(ref['printed_glossary_page'], 435);
      expect(ref['pdf_glossary_page'], 219);
      expect(ref['printed_lesson_page'], 377);
      expect(ref['pdf_lesson_page'], 161);
    }
  });
}
