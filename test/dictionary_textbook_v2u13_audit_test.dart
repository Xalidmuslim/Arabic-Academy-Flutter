import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index13(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 13 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 13 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 13);
    final refs = unit.expand((word) => word.bookReferences).where(index13);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(48, (i) => i + 1)));
    expect(unit.length, 73);
    for (final (id, pos, pdf, headword) in [
      ('bayna_print39_20261207_001', 1, 131, 'اِبْتِعاد'),
      ('l2u13_026', 2, 131, 'اِتَّحَدَ / يَتَّحِدُ'),
      ('bayna_scan_v1_060', 3, 135, 'أَجْمَل'),
      ('bayna_print41_20261207_012', 4, 122, 'اِحْتَلَّ / يَحْتَلُّ'),
      ('l4independent_20261025_b_053', 5, 131, 'اِسْتَعانَ / يَسْتَعِينُ'),
      ('bayna_scan_v1_282', 6, 135, 'أَسْماك'),
      ('bayna_print50_20261207_002', 7, null, 'اِشْتَغَلَ / يَشْتَغِلُ'),
      ('bayna_scan_v1_355', 8, 122, 'أَصْغَر'),
      ('ind_adjective_context_20261025_121', 9, null, 'أَصْلِيَّة'),
      ('editorial_verbs_social_20261025_031', 10, 122, 'أَنْقَذَ / يُنْقِذُ'),
      ('bayna_print42_20261207_008', 11, 135, 'بِاخْتِصار'),
      ('level1_topic1_004', 12, 131, 'حالٌ'),
      ('l2u12_026', 13, 127, 'حَقَّقَ / يُحَقِّقُ'),
      ('l2u05_029', 14, 122, 'حَلَّ / يَحُلُّ'),
      ('l3u12_025', 15, 123, 'حَلّ'),
      ('bayna_textbook_v2u13_016', 16, 127, 'حَيَوانِيَّة'),
      ('ind_noun_environment_20261026_041', 17, 127, 'خَلِيج'),
      ('bayna_textbook_v2u13_018', 18, 131, 'داخِلِيَّة'),
      ('bayna_textbook_v2u13_019', 19, 127, 'رَبّ'),
      ('ind_adjective_context_20261025_093', 20, 127, 'زِراعِيَّة'),
      ('level1_topic1_025', 21, 122, 'سُؤال'),
      ('bayna_textbook_v2u13_022', 22, null, 'سَيِّئات'),
      ('bayna_textbook_v2u13_023', 23, 127, 'شَمِلَ / يَشْمَلُ'),
      ('bayna_textbook_v2u13_024', 24, null, 'صَهْيُونِيَّة'),
      ('bayna_textbook_v2u13_025', 25, 127, 'طائِعَة'),
      ('bayna_textbook_v2u13_026', 26, 136, 'عَظِيم'),
      ('ind_noun_commerce_20261026_049', 27, 135, 'عُمْلَة'),
      ('l3u15_019', 28, 131, 'عَهْد'),
      ('editorial_agriculture_20261026_110', 29, 135, 'فُول'),
      ('l2u11_014', 30, 127, 'قِبْلَة'),
      ('editorial_culinary_20261026_118', 31, 135, 'كاكاو'),
      ('bayna_textbook_v2u13_032', 32, 127, 'كُرَة أَرْضِيَّة'),
      ('bayna_textbook_v2u13_033', 33, 135, 'مَبانِي'),
      ('l2u13_006', 34, 127, 'مُحِيط'),
      ('bayna_textbook_v2u13_035', 35, 127, 'مَزايا'),
      ('l2u13_005', 36, 122, 'مِساحَة'),
      ('bayna_textbook_v2u13_037', 37, 135, 'مَطّاط'),
      ('bayna_textbook_v2u13_038', 38, 127, 'مَعْدِنِيَّة'),
      ('bayna_textbook_v2u13_039', 39, 135, 'مُقَدَّسَة'),
      ('l2u04_007', 40, 127, 'مَمَرّات'),
      ('ind_adjective_cognition_20261025_073', 41, 131, 'مُمْكِن'),
      ('bayna_textbook_v2u13_042', 42, 131, 'مُنازَعات'),
      ('l2u13_004', 43, 127, 'مَناطِق'),
      ('bayna_textbook_v2u13_044', 44, 131, 'مَهْمُوم'),
      ('bayna_textbook_v2u13_045', 45, 135, 'نَصارَى'),
      ('l2u13_014', 46, 135, 'نِفْط'),
      ('bayna_textbook_v2u13_047', 47, 135, 'وَسَط'),
      ('bayna_textbook_v2u13_048', 48, 122, 'يا لَها'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (ref) => index13(ref) && ref['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 435);
      expect(ref['pdf_glossary_page'], 229);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    final area = unit.singleWhere((w) => w.id == 'l2u13_005');
    expect(area.arabic, 'مِسَاحَةٌ');
    expect(words.where((w) => w.arabic == 'مَسَاحَةٌ'), isEmpty);
    final verb = words.singleWhere(
      (w) => w.id == 'editorial_verbs_learning_20261025_052',
    );
    expect(verb.bookReferences.any(index13), isFalse);
    expect(unit.where((word) => word.bookReferences.any(index13)).length, 48);
  });
}
