import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index3(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 3 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 3 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 3);
    final refs = unit.expand((word) => word.bookReferences).where(index3);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(49, (i) => i + 1)));
    expect(unit.length, 78);
    for (final (id, pos, pdf, headword) in [
      ('bayna_scan_v1_001', 1, 70, 'أَبَاحَ / يُبِيحُ'),
      ('ind_adjective_character_20261025_056', 2, 69, 'اجْتِمَاعِيٌّ'),
      ('l4draft06_024', 3, 68, 'إِجْرَاء'),
      ('bayna_scan_v1_053', 4, 69, 'أَجْزَاء'),
      ('bayna_scan_v1_055', 5, 69, 'أَجْلِ (مِنْ أَجْلِ)'),
      ('bayna_scan_v1_101', 6, null, 'أَحَلَّ / يُحِلُّ'),
      ('bayna_print42_20261207_012', 7, 69, 'اخْتِلَاطٌ'),
      ('l3u03_033', 8, 68, 'اسْتَقَرَّ / يَسْتَقِرُّ'),
      ('bayna_scan_v1_383', 9, 68, 'إِضْعَافٌ'),
      ('l3u03_001', 10, 68, 'أَقَلِّيَّاتٌ'),
      ('editorial_verbs_social_20261025_097', 11, 69, 'أَكْمَلَ / يُكْمِلُ'),
      ('l3u03_011', 12, 69, 'انْدِمَاجٌ'),
      ('bayna_print33_20261206_012', 13, 69, 'إِنْشَاءٌ'),
      ('bayna_print35_20261206_025', 14, 69, 'أَوْجَبَ / يُوجِبُ'),
      ('bayna_textbook_v3u03_015', 15, 69, 'تَابُوتٌ'),
      ('l4independent_20261025_a_009', 16, 69, 'تَخْصِيصٌ'),
      ('l4draft02_010', 17, 69, 'تَعَدُّدُ (الزَّوْجَاتِ)'),
      ('bayna_textbook_v3u03_018', 18, 69, 'تَكْفِينٌ'),
      ('ind_noun_commerce_20261026_116', 19, 69, 'تَوْزِيعٌ'),
      ('bayna_textbook_v3u03_020', 20, 69, 'حِجَابٌ'),
      ('editorial_verbs_nature_20261025_030', 21, 68, 'ذَابَ / يَذُوبُ'),
      ('l1u14_022', 22, null, 'ذَبَحَ / يَذْبَحُ'),
      ('bayna_textbook_v3u03_023', 23, null, 'رَزَقَ / يَرْزُقُ'),
      ('semantic_polysemy_20261025_061', 24, 68, 'سُلْطَةٌ'),
      ('bayna_textbook_v3u03_025', 25, 68, 'صُعُوبَةٌ'),
      ('bayna_textbook_v3u03_026', 26, 69, 'صُنْدُوقٌ'),
      ('bayna_textbook_v3u03_027', 27, null, 'طَرَدَ / يَطْرُدُ'),
      ('bayna_textbook_v3u03_028', 28, 68, 'عَارِفٌ'),
      ('bayna_textbook_v3u03_029', 29, 69, 'عَدَمٌ'),
      ('l2u14_005', 30, 69, 'قَانُونٌ'),
      ('bayna_textbook_v3u03_031', 31, 69, 'قُدْرَةٌ'),
      ('l2u14_014', 32, 68, 'قَضَايَا'),
      ('bayna_textbook_v3u03_033', 33, 68, 'قَوَامَةٌ'),
      ('bayna_textbook_v3u03_034', 34, 69, 'قَيْدٌ'),
      ('bayna_textbook_v3u03_035', 35, 69, 'لَجَأَ / يَلْجَأُ'),
      ('bayna_textbook_v3u03_036', 36, 69, 'مُحَجَّبَةٌ'),
      ('bayna_textbook_v3u03_037', 37, 69, 'مَدَنِيٌّ'),
      ('bayna_textbook_v3u03_038', 38, 69, 'مَشْرُوطٌ'),
      ('bayna_textbook_v3u03_039', 39, 69, 'مَقَابِرُ'),
      ('bayna_textbook_v3u03_040', 40, null, 'مِنْ قِبَلِ'),
      ('bayna_textbook_v3u03_041', 41, 69, 'مَوْتَى'),
      ('l3u08_019', 42, 69, 'مَوْقِفٌ'),
      ('bayna_textbook_v3u03_043', 43, 69, 'مِيرَاثٌ'),
      ('bayna_textbook_v3u03_041', 44, 69, 'مَيِّتٌ'),
      ('l4draft03_028', 45, 68, 'نَشْرٌ'),
      ('l2u12_030', 46, 68, 'وَاجَهَ / يُوَاجِهُ'),
      ('bayna_textbook_v3u03_047', 47, 69, 'وَاقِعٌ'),
      ('bayna_textbook_v3u03_048', 48, 69, 'وَزَارَاتٌ'),
      ('bayna_textbook_v3u03_049', 49, 68, 'وَفْقَ'),
    ]) {
      final card = unit.singleWhere((word) => word.id == id);
      final ref = card.bookReferences.singleWhere(
        (r) => index3(r) && r['printed_glossary_position'] == pos,
      );
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 173);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_headword'], headword);
    }
    final governance = unit.singleWhere(
      (w) => w.id == 'bayna_textbook_v3u03_033',
    );
    expect(governance.arabic, 'قِوَامَةٌ');
    expect(
      governance.bookReferences.singleWhere(index3)['printed_headword'],
      'قَوَامَةٌ',
    );
    final death = unit.singleWhere((w) => w.id == 'bayna_textbook_v3u03_041');
    final deathRefs = death.bookReferences.where(index3).toList();
    expect(
      deathRefs.map((r) => r['printed_glossary_position']),
      unorderedEquals([41, 44]),
    );
    expect(deathRefs.map((r) => r['index']), unorderedEquals([71, 79]));
    expect(unit.where((word) => word.bookReferences.any(index3)).length, 48);
  });
}
