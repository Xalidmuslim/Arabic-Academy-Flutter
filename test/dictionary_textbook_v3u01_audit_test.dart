import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

bool index1(Map<String, dynamic> ref) =>
    ref['book'] == 3 &&
    ref['part'] == 1 &&
    ref['chapter'] == 1 &&
    ref['source_type'] == 'print_textbook_index_position';

void main() {
  test('Level 3 unit 1 checks official index with witness and stable IDs', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .cast<String>()
          .map((path) => File(path).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 3, 1);
    final refs = unit.expand((word) => word.bookReferences).where(index1);
    final byPosition = {
      for (final ref in refs) ref['printed_glossary_position']: ref,
    };
    expect(byPosition.length, refs.length);
    expect(byPosition.keys, unorderedEquals(List.generate(41, (i) => i + 1)));
    expect(unit.length, 70);
    for (final (id, pos, pdf, headword) in [
      ('l2u14_038', 1, null, 'أَثْبَتَ / يُثْبِتُ'),
      ('bayna_textbook_v3u01_002', 2, null, 'الْأَحْرُفُ السَّبْعَةُ'),
      ('editorial_verbs_learning_20261025_007', 3, null, 'أَدْرَكَ / يُدْرِكُ'),
      ('bayna_print32_20261206_012', 4, 28, 'أَنْبِيَاءُ'),
      ('bayna_print33_20261206_004', 5, 28, 'أَنْزَلَ'),
      ('bayna_textbook_v3u01_006', 6, 28, 'إِنْس'),
      ('bayna_textbook_v3u01_007', 7, 29, 'بِوَاسِطَة'),
      ('bayna_textbook_v3u01_008', 8, 28, 'تَحَدَّى / يَتَحَدَّى'),
      ('bayna_textbook_v3u01_009', 9, 29, 'تُوُفِّيَ'),
      ('bayna_textbook_v3u01_010', 10, 28, 'جِنٌّ'),
      ('bayna_textbook_v3u01_011', 11, 29, 'جِهَادٌ'),
      ('l2u03_021', 12, 29, 'حُقُوقٌ'),
      ('l3u01_025', 13, 28, 'حِكْمَةٌ'),
      ('bayna_textbook_v3u01_014', 14, 28, 'دَلَّ / يَدُلُّ'),
      ('ind_adjective_context_20261025_002', 15, 29, 'سَابِقٌ'),
      ('bayna_textbook_v3u01_016', 16, null, 'سَلِمَ / يَسْلَمُ'),
      ('l3u01_008', 17, 29, 'سُوَرٌ'),
      ('bayna_textbook_v2u13_023', 18, 29, 'شَمِلَ'),
      ('bayna_textbook_v3u01_019', 19, 29, 'صَحَابَةٌ'),
      ('l3u11_003', 20, 28, 'عِبْرَةٌ'),
      ('bayna_textbook_v3u01_021', 21, 28, 'عَصَا'),
      ('bayna_textbook_v3u01_022', 22, 29, 'عَقَائِدُ'),
      ('bayna_textbook_v3u01_023', 23, 29, 'فِتْنَةٌ'),
      ('l2u11_027', 24, 29, 'فَرَائِضُ'),
      ('l3u01_010', 25, 29, 'قُرَّاء'),
      ('l1u15_012', 26, 28, 'قُلُوبٌ'),
      ('bayna_textbook_v3u01_027', 27, 29, 'كَادَ / يَكَادُ'),
      ('bayna_textbook_v3u01_028', 28, null, 'مَادِّيٌّ'),
      ('bayna_textbook_v3u01_029', 29, 29, 'مُرْتَدٌّ'),
      ('bayna_textbook_v3u01_030', 30, 29, 'الْمُصْحَفُ الْإِمَامُ'),
      ('l3u01_028', 31, 29, 'مُصْحَفٌ'),
      ('l2u05_009', 32, 29, 'مَعَارِفُ'),
      ('l3u01_001', 33, 28, 'مُعْجِزَةٌ'),
      ('bayna_textbook_v3u01_034', 34, null, 'مَعْنَوِيٌّ'),
      ('ind_noun_environment_20261026_072', 35, null, 'مَنْجَمٌ'),
      ('bayna_textbook_v3u01_036', 36, 29, 'مَوْقِعَةٌ'),
      ('bayna_textbook_v3u01_037', 37, 28, 'نَاقَةٌ'),
      ('bayna_textbook_v3u01_038', 38, 29, 'نُزُولٌ'),
      ('l4draft08_018', 39, 29, 'نُسْخَةٌ'),
      ('bayna_textbook_v3u01_040', 40, null, 'وَحْدَانِيَّةُ اللَّهِ'),
      ('bayna_textbook_v2u11_050', 41, 28, 'يَوْمُ الْقِيَامَةِ'),
    ]) {
      final word = unit.singleWhere((w) => w.id == id);
      final ref = word.bookReferences.singleWhere(index1);
      expect(ref, equals(byPosition[pos]));
      expect(ref['printed_glossary_page'], 173);
      expect(ref['pdf_glossary_page'], 200);
      expect(ref['pdf_lesson_page'], pdf);
      expect(ref['printed_lesson_page'], pdf == null ? null : pdf - 26);
      expect(ref['printed_headword'], headword);
    }
    expect(unit.where((word) => word.bookReferences.any(index1)).length, 41);
    final sura = unit.singleWhere((w) => w.id == 'l3u01_008');
    expect(sura.bookReferences.singleWhere(index1)['index'], 8);
    for (final (id, index) in [
      ('l3u01_010', 10),
      ('l3u01_028', 28),
      ('l3u01_001', 1),
    ]) {
      expect(
        unit
            .singleWhere((w) => w.id == id)
            .bookReferences
            .singleWhere(index1)['index'],
        index,
      );
    }
    final heart = unit.singleWhere((w) => w.id == 'l1u15_012');
    expect(
      heart.bookReferences.any(
        (ref) => ref['book'] == 1 && ref['chapter'] == 15,
      ),
      isTrue,
    );
    final mine = unit.singleWhere(
      (w) => w.id == 'ind_noun_environment_20261026_072',
    );
    expect(mine.arabic, 'مَنْجَمٌ');
    expect(
      mine.bookReferences.singleWhere(index1).containsKey('pdf_lesson_page'),
      isFalse,
    );
    final day = unit.singleWhere((w) => w.id == 'bayna_textbook_v2u11_050');
    expect(
      day.bookReferences.any((ref) => ref['book'] == 2 && ref['chapter'] == 11),
      isTrue,
    );
    final wisdom = unit.singleWhere((w) => w.id == 'l3u01_025');
    expect(wisdom.bookReferences.singleWhere(index1)['index'], 25);
    expect(
      wisdom.bookReferences.any(
        (ref) => ref['book'] == 2 && ref['chapter'] == 12,
      ),
      isTrue,
    );
  });
}
