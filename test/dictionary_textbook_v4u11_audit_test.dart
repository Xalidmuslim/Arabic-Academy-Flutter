import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 11 retains stable cards and its source', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 11);
    final expected = [
      ('l1u11_025', 'ازْدَحَمَ / يَزْدَحِم'),
      ('bayna_scan_v1_273', 'الأُسْقُفِ'),
      ('l3u09_016', 'أَصْلِ'),
      ('bayna_scan_v1_458', 'أَعْلَى'),
      ('l1u13_015', 'أَقَام'),
      ('bayna_scan_v1_571', 'أَكَبّ'),
      ('bayna_print30_20261206_010', 'أَمْسَى'),
      ('bayna_print37_20261206_003', 'أوقد / يوقِدُ'),
      ('bayna_print38_20261206_013', 'أَيْقَنَ'),
      ('l2u05_004', 'الباحِثُ'),
      ('bayna_textbook_v4u11_011', 'بسط / يَبْسُطُ'),
      ('bayna_textbook_v4u11_012', 'البَلْدَةُ'),
      ('bayna_textbook_v4u11_013', 'تَحَدَّثَ / يَتَحَدَّثُ'),
      ('bayna_textbook_v4u11_014', 'تَقَاصَف / يَتَقَاصَفُ'),
      ('bayna_textbook_v4u11_015', 'جَنازَة'),
      ('bayna_textbook_v4u11_016', 'حَرّة'),
      ('bayna_textbook_v4u11_017', 'حَنيف'),
      ('bayna_textbook_v4u11_018', 'خاتَمَ'),
      ('bayna_textbook_v4u11_019', 'خاطب / يُخاطِبُ'),
      ('bayna_textbook_v4u11_020', 'رَجَفَ / يَرْجُفُ'),
      ('bayna_textbook_v2u04_020', 'رَحَلَ / يَرْحَلُ'),
      ('bayna_textbook_v4u11_022', 'رِداء'),
      ('bayna_textbook_v4u11_023', 'رَعْشَةٌ'),
      ('bayna_textbook_v4u11_024', 'رَكْبٌ'),
      ('bayna_textbook_v4u11_025', 'زَعَمَ / يَزْعُم'),
      ('editorial_verbs_home_20261025_084', 'سَقَطَ / يسقُطُ'),
      ('bayna_textbook_v4u11_027', 'سَيِّد'),
      ('l2u11_017', 'صَدَقة'),
      ('semantic_polysemy_20261025_027', 'ظَهْر'),
      ('bayna_textbook_v4u11_030', 'عابِد'),
      ('l3u03_025', 'غُرْبَةٍ'),
      ('bayna_textbook_v4u11_032', 'قاتَلَ / يُقاتِلُ'),
      ('bayna_textbook_v4u11_033', 'قاطِن'),
      ('bayna_textbook_v4u11_034', 'قبّل / يُقَبِّلُ'),
      ('l1u13_014', 'قَدِمَ / يَقْدُمُ'),
      ('l1u11_009', 'قُرَى'),
      ('bayna_textbook_v4u11_037', 'كاهِلِ'),
      ('bayna_textbook_v4u11_038', 'كَنيسَة'),
      ('bayna_textbook_v4u11_039', 'مَجوسِيّ'),
      ('l4draft08_023', 'معالمِ'),
      ('l2u11_019', 'نارِ'),
      ('bayna_textbook_v4u11_042', 'نُبُوّة'),
      ('bayna_textbook_v4u11_043', 'نَخْل'),
      ('bayna_textbook_v4u11_044', 'نَخْلَة'),
      ('bayna_textbook_v4u11_045', 'نَذَرَ / يَنْذُرُ'),
      ('l3u16_032', 'وَصَفَ / يَصِفُ'),
    ];
    final exact = unit
        .expand((word) => word.bookReferences)
        .where(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['part'] == 2 &&
              r['chapter'] == 11,
        );
    expect(
      exact.map((r) => r['printed_glossary_position']),
      unorderedEquals(List.generate(expected.length, (i) => i + 1)),
    );
    final ceilings = words.singleWhere((w) => w.id == 'bayna_scan_v1_274');
    expect(
      ceilings.bookReferences.any(
        (r) => r['book'] == 4 && r['chapter'] == 11,
      ),
      isFalse,
    );
    final sifting = words.singleWhere(
      (word) => word.id == 'editorial_culinary_20261026_035',
    );
    expect(sifting.bookReferences.any((r) => r['book'] == 4 && r['chapter'] == 11), isFalse);
    expect(unit.any((word) => word.id == 'editorial_culinary_20261026_035'), isFalse);
    for (var i = 0; i < expected.length; i++) {
      final item = expected[i];
      final (id, headline) = item;
      final word = unit.singleWhere((w) => w.id == id);
      final ref = word.bookReferences.singleWhere(
        (r) => r['book'] == 4 && r['part'] == 2 && r['chapter'] == 11,
      );
      expect(ref['printed_headword'], headline);
      expect(ref['index'], 26 + i);
      expect(ref['printed_glossary_position'], i + 1);
      expect(ref['printed_glossary_page'], 434);
      expect(ref['pdf_glossary_page'], 218);
      expect(ref['printed_lesson_page'], id == 'l4draft08_023' ? isNull : 279);
      expect(ref['pdf_lesson_page'], id == 'l4draft08_023' ? isNull : 63);
    }
  });
}
