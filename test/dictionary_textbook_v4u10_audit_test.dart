import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 10 retains stable cards and its source', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 10);
    final expected = [
      ('bayna_print02_restored_20261118_002', 'الإِبطِ'),
      ('bayna_print09_13_restored_20261119_003', 'الأَذَى'),
      ('bayna_print09_13_restored_20261119_004', 'الأَراكِ'),
      ('bayna_scan_v1_184', 'أَرْجُلَ'),
      ('bayna_scan_v1_232', 'إزالَةُ'),
      ('bayna_print44_20261207_011', 'الاسْتِحدادُ'),
      ('bayna_textbook_v4u10_007', 'اطَّهَّرَ'),
      ('bayna_scan_v1_413', 'الأَظافِرِ'),
      ('l2u03_028', 'الالتِزامِ'),
      ('bayna_textbook_v4u10_010', 'إِماطَةُ'),
      null,
      ('bayna_textbook_v4u10_012', 'تَخَلّصُ'),
      ('editorial_verbs_nature_20261025_025', 'تَفَرّقَ / يَتَفَرّقُ'),
      ('editorial_agriculture_20261026_094', 'تَقليمُ'),
      ('bayna_textbook_v4u10_015', 'جُنُب'),
      ('bayna_textbook_v4u10_016', 'حَياءُ'),
      ('bayna_textbook_v4u10_017', 'خِتانُ'),
      ('bayna_textbook_v4u10_018', 'ذَوقِ'),
      ('bayna_textbook_v4u10_019', 'رَوائِحِ'),
      ('bayna_textbook_v4u10_020', 'زَوائِدِ'),
      ('bayna_textbook_v4u10_021', 'سُنَنِ'),
      ('bayna_textbook_v4u10_022', 'سِواكِ'),
      ('bayna_textbook_v4u10_023', 'شارِب'),
      ('bayna_textbook_v4u10_024', 'شُعْبَةٌ'),
      ('bayna_textbook_v4u10_025', 'شَعْث'),
      ('editorial_verbs_nature_20261025_085', 'شَقّ / يَشُقّ'),
      ('bayna_textbook_v4u10_027', 'غالِبًا'),
      ('bayna_textbook_v4u10_028', 'فَضَلاتُ'),
      ('bayna_textbook_v4u10_029', 'قَصّ'),
      ('bayna_textbook_v4u10_030', 'قُمامَة'),
      ('bayna_textbook_v4u10_031', 'كَريهَة'),
      ('bayna_textbook_v4u10_032', 'كَعْب'),
      ('bayna_textbook_v4u10_033', 'مَرَافِق'),
      ('bayna_textbook_v4u10_034', 'مَرضاةٌ'),
      ('bayna_textbook_v4u10_035', 'مس / يَمَسُّ'),
      ('bayna_textbook_v4u10_036', 'مَطْهَرَةٌ'),
      ('bayna_textbook_v4u10_037', 'مُطَهِّرَة'),
      ('bayna_textbook_v4u10_038', 'مَعاجين'),
      ('l1u14_009', 'مَقامَ'),
      ('bayna_textbook_v4u10_040', 'مَكْنُون'),
      ('bayna_print37_20261206_018', 'نَأوي'),
      ('bayna_textbook_v4u10_042', 'نَتْفُ'),
      ('bayna_textbook_v4u10_043', 'وُجُوهَ'),
      ('bayna_textbook_v4u10_044', 'وَسِخَةٌ'),
      ('l2u01_021', 'وِقايَةٌ'),
    ];
    final exact = unit
        .expand((word) => word.bookReferences)
        .where(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['part'] == 2 &&
              r['chapter'] == 10,
        );
    expect(
      exact.map((r) => r['printed_glossary_position']),
      unorderedEquals(List.generate(45, (i) => i + 1)..remove(11)),
    );
    final hair = unit.singleWhere((w) => w.id == 'bayna_textbook_v4u10_025');
    expect(hair.arabic, 'شَعِثٌ');
    final comparative = words.singleWhere((w) => w.id == 'bayna_scan_v1_410');
    expect(
      comparative.bookReferences.any(
        (r) => r['book'] == 4 && r['chapter'] == 10,
      ),
      isFalse,
    );
    for (var i = 0; i < expected.length; i++) {
      final item = expected[i];
      if (item == null) continue;
      final (id, headline) = item;
      final word = unit.singleWhere((w) => w.id == id);
      final ref = word.bookReferences.singleWhere(
        (r) => r['book'] == 4 && r['part'] == 2 && r['chapter'] == 10,
      );
      expect(ref['printed_headword'], headline);
      expect(ref['index'], 26 + i);
      expect(ref['printed_glossary_position'], i + 1);
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 218);
      expect(ref['printed_lesson_page'], 259);
      expect(ref['pdf_lesson_page'], 43);
    }
  });
}
