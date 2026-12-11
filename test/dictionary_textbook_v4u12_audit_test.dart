import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 12 keeps the original cards and printed order', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 12);
    final expected = [
      ('bayna_scan_v1_024', 'إِثارَةِ'),
      ('bayna_scan_v1_106', 'أَحْمَقُ'),
      ('bayna_scan_v1_125', 'آخِرَة'),
      ('bayna_scan_v1_209', 'أزعج / يُزْعِجُ'),
      ('bayna_print48_20261207_002', 'الاسْتِمْتَاعِ'),
      ('bayna_print48_20261207_006', 'اسْتَمْسِكْ / يَسْتَمْسِكُ'),
      ('bayna_textbook_v4u12_007', 'أسعد / يُسْعِدُ'),
      ('bayna_print54_20261207_002', 'اقْتَصَرَ'),
      ('ind_adjective_character_20261025_010', 'أَمينٌ'),
      ('bayna_textbook_v4u12_010', 'أهْلَكَ / يُهْلِكُ'),
      ('bayna_print36_20261206_004', 'أودى'),
      ('bayna_textbook_v4u12_012', 'بالى / يُبالي'),
      ('bayna_textbook_v4u12_013', 'البَلاءِ'),
      ('bayna_textbook_v4u12_014', 'جِدارَ'),
      ('bayna_textbook_v4u12_015', 'جَفاء'),
      ('bayna_textbook_v4u12_016', 'جَليس'),
      ('bayna_textbook_v4u12_017', 'جَهِلَ / يَجْهَلُ'),
      ('bayna_textbook_v4u12_018', 'جَهَنَّمَ'),
      ('bayna_textbook_v4u12_019', 'حِلْيَةٌ'),
      ('bayna_textbook_v4u12_020', 'حمّلَ / يُحَمِّلُ'),
      ('bayna_textbook_v4u12_021', 'خامِدِ'),
      ('bayna_textbook_v4u12_022', 'خانَ / يَخونُ'),
      ('l4draft01_032', 'خُلاصَةٌ'),
      ('bayna_textbook_v4u12_024', 'خِلالَ (صِفات)'),
      ('bayna_textbook_v4u12_025', 'خَمْرِ'),
      ('bayna_textbook_v4u12_026', 'رِضا'),
      ('bayna_textbook_v4u12_027', 'زِينَةً'),
      ('bayna_textbook_v4u12_028', 'ساءَ'),
      ('bayna_textbook_v4u12_029', 'سَرّ / يَسُرُّ'),
      ('editorial_home_20261025_012', 'سُلّم'),
      ('bayna_textbook_v4u12_031', 'سلّى / يُسَلّي'),
      ('bayna_textbook_v4u12_032', 'سَمْت'),
      ('l2u09_013', 'شَبَكَة'),
      ('bayna_textbook_v4u12_034', 'شَرَف'),
      ('bayna_textbook_v4u12_035', 'صادَقَ / يُصادِقُ'),
      ('bayna_textbook_v4u12_036', 'صَعُبَ / يَصْعُبُ'),
      ('editorial_verbs_learning_20261025_066', 'صَنِّف'),
      ('bayna_textbook_v4u12_038', 'طَبْعِ'),
      ('bayna_textbook_v4u12_039', 'طبقات'),
      ('bayna_textbook_v4u12_040', 'طَرائِق'),
      ('bayna_textbook_v4u12_041', 'ظَريفٌ'),
      ('bayna_textbook_v4u12_042', 'عاهَدَ / يُعاهِدُ'),
      ('bayna_textbook_v4u12_043', 'عِشْرَة'),
      ('bayna_textbook_v4u12_044', 'غَشّ / يَغِشُّ'),
      ('bayna_textbook_v4u12_045', 'غِلْظَة'),
      ('bayna_textbook_v4u12_046', 'فاحِشٌ'),
      ('bayna_textbook_v4u12_047', 'مُؤْنِسٌ'),
      ('ind_adjective_character_20261025_086', 'مُتَعَبِّدٌ'),
      ('bayna_textbook_v4u12_049', 'مُتَّقٍ'),
      ('bayna_textbook_v4u12_050', 'مُزْعِجٌ'),
      ('bayna_textbook_v4u12_051', 'مُضْطَرّ'),
      ('bayna_textbook_v4u12_052', 'مُعينٌ'),
      ('l2u01_019', 'مِقياس'),
      ('bayna_textbook_v4u12_054', 'مُمْتِعٌ'),
      ('bayna_textbook_v4u12_055', 'مَنْصِب'),
      ('l3u09_014', 'ميزان'),
      ('bayna_textbook_v4u12_057', 'نَفْعُ'),
      ('semantic_polysemy_20261025_040', 'وَرَقة'),
    ];
    bool verified(Map<String, dynamic> ref) =>
        ref['source_type'] == 'print_textbook_index_position' &&
        ref['book'] == 4 &&
        ref['part'] == 2 &&
        ref['chapter'] == 12;
    final comparative = words.singleWhere(
      (word) => word.id == 'bayna_textbook_v2u08_004',
    );
    expect(comparative.bookReferences.any(verified), isFalse);
    final temporal = words.singleWhere(
      (word) => word.id == 'bayna_textbook_v2u05_032',
    );
    expect(temporal.bookReferences.any(verified), isFalse);
    final azimuth = words.singleWhere(
      (word) => word.id == 'editorial_astronomy_20261026_138',
    );
    expect(azimuth.bookReferences.any(verified), isFalse);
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
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 218);
      final indexedOnly = id == 'bayna_textbook_v4u12_020';
      expect(ref['printed_lesson_page'], indexedOnly ? isNull : 301);
      expect(ref['pdf_lesson_page'], indexedOnly ? isNull : 85);
    }
  });
}
