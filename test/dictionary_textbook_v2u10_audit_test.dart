import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index10(Map<String, dynamic> ref) =>
    ref['book'] == 2 &&
    ref['part'] == 2 &&
    ref['chapter'] == 10 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 2 unit 10 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 2, 10);
    final refs = unit.expand((word) => word.bookReferences).where(index10);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(58, (i) => i + 1)));
    expect(unit.length, 81);
    for (final (id, pos, pdf, headword) in [
      ('l4draft03_024', 1, 53, 'أَداء'),
      ('bayna_scan_v1_170', 2, 57, 'إِذَنْ'),
      ('l2u10_024', 3, 53, 'أَزالَ / يُزِيلُ'),
      ('bayna_print46_20261207_004', 4, 48, 'اِسْتَعْمَلَ / يَسْتَعْمِلُ'),
      ('l2u10_023', 5, 48, 'اِغْتَسَلَ / يَغْتَسِلُ'),
      ('bayna_textbook_v2u10_006', 6, 57, 'أَكَلات'),
      ('bayna_textbook_v2u10_007', 7, 57, 'أَكْواب'),
      ('bayna_print31_20261206_009', 8, 61, 'أَمْوال'),
      ('l2u03_041', 9, 61, 'أَنْفَقَ / يُنْفِقُ'),
      ('bayna_print62_20261207_007', 10, 61, 'اِهْتِمام'),
      ('bayna_print36_20261206_016', 11, 53, 'أَوْساخ'),
      ('l2u10_018', 12, 53, 'بِيئَة'),
      ('bayna_textbook_v2u10_013', 13, 57, 'تَسَمُّم'),
      ('bayna_textbook_v2u10_014', 14, 53, 'تَكَرَّرَ / يَتَكَرَّرُ'),
      ('l1u9_012', 15, 48, 'ثِياب'),
      ('bayna_textbook_v2u10_016', 16, 61, 'جابَ / يَجوبُ'),
      ('bayna_textbook_v2u10_017', 17, 53, 'جَسَد'),
      ('bayna_textbook_v2u10_018', 18, 53, 'جَنَابَة'),
      ('bayna_textbook_v2u10_019', 19, 57, 'حالًا'),
      ('l2u15_008', 20, 61, 'حاوِيَة'),
      ('bayna_textbook_v2u10_021', 21, 48, 'حَثَّ / يَحُثُّ'),
      ('l2u02_009', 22, 61, 'حَدائِق'),
      ('bayna_textbook_v2u10_023', 23, 61, 'حَرَقَ / يَحْرِقُ'),
      ('bayna_textbook_v2u10_024', 24, null, 'حَطَّ / يَحُطُّ'),
      ('bayna_textbook_v2u10_025', 25, 53, 'حَيْض'),
      ('ind_adjective_context_20261025_032', 26, 61, 'خاصَّة'),
      ('l2u09_005', 27, 61, 'دَوْلَة'),
      ('bayna_textbook_v2u10_028', 28, null, 'ذُباب'),
      ('bayna_textbook_v2u10_029', 29, 57, 'رُبَّما'),
      ('bayna_textbook_v2u10_030', 30, 57, 'صِحِّيّ'),
      ('l2u10_001', 31, 53, 'طَهارَة'),
      ('l2u11_004', 32, 53, 'عِبادات'),
      ('l2u10_015', 33, 48, 'عِطْر'),
      ('l2u06_002', 34, 57, 'عُمَّال'),
      ('bayna_textbook_v2u10_035', 35, 53, 'غُسْل'),
      ('l1u15_034', 36, 61, 'قاسَ / يَقِيسُ'),
      ('l2u10_003', 37, 61, 'قَذارَة'),
      ('editorial_verbs_learning_20261025_036', 38, 57, 'لاحَظَ / يُلاحِظُ'),
      ('bayna_textbook_v2u10_039', 39, 57, 'لَذِيذ'),
      ('bayna_textbook_v2u10_040', 40, 48, 'ما أَطْيَبَ'),
      ('bayna_textbook_v2u10_041', 41, 61, 'مُتَحَضِّرَة'),
      ('bayna_textbook_v2u10_042', 42, 61, 'مُتَخَلِّفَة'),
      ('bayna_textbook_v2u10_043', 43, 53, 'مَرَّات'),
      ('l2u03_018', 44, 61, 'مَسْؤُولِيَّة'),
      ('ind_adjective_context_20261025_018', 45, 53, 'مُسْتَمِرَّة'),
      ('bayna_textbook_v2u10_046', 46, 53, 'مَسْكَن'),
      ('bayna_textbook_v2u10_047', 47, 48, 'مَلْبَس'),
      ('bayna_textbook_v2u10_048', 48, null, 'مِنْ أَدَب (= مِنْ أَخْلاق)'),
      ('ind_adjective_context_20261025_153', 49, 48, 'مُهِمّ'),
      ('l3u03_008', 50, 61, 'مُواطِن'),
      ('editorial_verbs_nature_20261025_011', 51, 54, 'نَزَلَ / يَنْزِلُ'),
      ('bayna_textbook_v2u10_052', 52, 57, 'نَظِيف'),
      ('bayna_textbook_v2u10_053', 53, 53, 'نِفاس'),
      ('l2u10_012', 54, 61, 'نُفَايَات'),
      ('ind_noun_environment_20261026_090', 55, 61, 'نَوْعانِ'),
      ('semantic_polysemy_20261025_004', 56, 53, 'وَجْه'),
      ('bayna_textbook_v2u10_057', 57, 53, 'وُضُوء'),
      ('semantic_polysemy_20261025_003', 58, 53, 'يَد'),
    ]) {
      final word = unit.singleWhere((word) => word.id == id);
      final ref = word.bookReferences.singleWhere(
        (r) => index10(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 228);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf + 206);
      expect(ref['printed_headword'], headword);
    }
    final replyParticle = unit.singleWhere(
      (word) => word.id == 'bayna_scan_v1_170',
    );
    expect(
      replyParticle.bookReferences.any(
        (ref) =>
            ref['book'] == 1 &&
            ref['chapter'] == 16 &&
            ref['printed_glossary_position'] == 2,
      ),
      isTrue,
    );
    expect(unit.where((word) => word.bookReferences.any(index10)).length, 58);
  });
}
