import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 16 keeps the original cards and printed order', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 16);
    expect(unit.length, 75);
    final expected = [
      ('bayna_scan_v1_004', 'أَبْحَرَ / تُبْحِرُ'),
      ('bayna_print41_20261207_009', 'الاحْتِكَاك'),
      ('l2u16_040', 'اخْتَرَعَ / يَخْتَرِعُ'),
      ('bayna_print48_20261207_005', 'اسْتِمْرَار'),
      ('bayna_scan_v1_277', 'الأَسْلَاك'),
      ('ind_noun_health_20261025_123', 'أَشِعَّة'),
      ('l2u16_014', 'الآلَات'),
      ('bayna_print56_20261207_011', 'امْتَصَّ / تَمْتَصُّ'),
      ('bayna_print60_20261207_008', 'انْفِجَارِيَّة'),
      ('bayna_print37_20261206_016', 'الآوِنَة'),
      ('bayna_textbook_v4u16_011', 'بَاطِن'),
      ('l3u14_011', 'بُخَار'),
      ('bayna_textbook_v4u16_013', 'بُخَارِيَّة'),
      ('l2u16_011', 'البَطَّارِيَّات'),
      ('bayna_textbook_v4u16_015', 'تَحْرِيك'),
      ('editorial_daily_travel_20261025_020', 'تَحْوِيل'),
      ('l4draft01_010', 'تَرْكِيب'),
      ('l2u16_003', 'تَيَّار'),
      ('ind_adjective_material_20261025_087', 'جَافَّة'),
      ('editorial_verbs_nature_20261025_076', 'جَرَفَ / يَجْرُفُ'),
      ('bayna_textbook_v4u16_021', 'حَجَر'),
      ('l1u15_007', 'حَرَارَة'),
      ('bayna_textbook_v4u16_023', 'حَرَارِيَّة'),
      ('ind_noun_health_20261025_030', 'حَرْق'),
      ('editorial_energy_utilities_20261027_053', 'خَلَايَا'),
      ('editorial_astronomy_20261025_059', 'دَارَ / تَدُورُ'),
      ('bayna_textbook_v4u16_027', 'رَحَى'),
      ('l2u16_008', 'رِيَاح'),
      ('bayna_textbook_v4u16_029', 'سَخَّنَ / يُسَخِّنُ'),
      ('editorial_earth_20261025_b_024', 'سُدُود'),
      ('bayna_textbook_v3u11_028', 'سُطُوح'),
      ('bayna_textbook_v4u16_032', 'سُهُولَة'),
      ('bayna_textbook_v4u16_033', 'شَاسِعَة'),
      ('bayna_textbook_v4u16_034', 'شِرَاعِيّ'),
      ('bayna_textbook_v4u16_035', 'شَكْل'),
      ('ind_noun_environment_20261026_055', 'شَلَّالَات'),
      ('ind_noun_environment_20261026_070', 'صُخُور'),
      ('bayna_textbook_v4u16_038', 'طَوَاحِين'),
      ('ind_noun_transport_20261026_116', 'قَاطِرَات'),
      ('bayna_textbook_v4u16_040', 'كَمِّيَّات'),
      ('l1u11_024', 'لَوَّثَ / يُلَوِّثُ'),
      ('bayna_textbook_v4u16_042', 'مُتَسَاقِطَة'),
      ('ind_adjective_context_20261025_045', 'مُتَوَفِّرَة'),
      ('bayna_textbook_v2u08_042', 'مَظَاهِر'),
      ('bayna_textbook_v4u16_045', 'مَعَامِل'),
      ('ind_adjective_cognition_20261025_077', 'مَقْبُولَة'),
      ('bayna_textbook_v4u16_047', 'مَنَازِل'),
      ('bayna_textbook_v4u16_048', 'مِيكَانِيكِيَّة'),
      ('bayna_textbook_v4u16_049', 'نَفَّاثَة'),
      ('bayna_textbook_v4u16_050', 'نَوَاعِير'),
    ];
    expect(expected, hasLength(50));
    expect(unit.any((word) => word.id == 'l4u16_025'), isTrue);
    expect(unit.any((word) => word.id == 'editorial_computing_20261025_b_012'), isFalse);
    expect(unit.any((word) => word.id == 'ind_noun_transport_20261026_048'), isFalse);
    bool verified(Map<String, dynamic> ref) =>
        ref['source_type'] == 'print_textbook_index_position' &&
        ref['book'] == 4 &&
        ref['part'] == 2 &&
        ref['chapter'] == 16;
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
      expect(ref['printed_lesson_page'], 399);
      expect(ref['pdf_lesson_page'], 183);
    }
  });
}
