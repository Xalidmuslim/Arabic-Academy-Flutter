import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 8 preserves all fifty original positions', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 8);
    final expected = <String>[
      'bayna_scan_v1_099',
      'bayna_scan_v1_144',
      'editorial_daily_society_20261025_025',
      'ind_noun_community_20261026_128',
      'bayna_scan_v1_230',
      'l2u02_034',
      'bayna_scan_v1_349',
      'ind_noun_transport_20261026_046',
      'bayna_scan_v1_501',
      'ind_adjective_context_20261025_164',
      'l4draft04_035',
      'l2u05_001',
      'bayna_textbook_v4u08_013',
      'ind_noun_technology_20261026_054',
      'l2u12_023',
      'bayna_textbook_v4u08_016',
      'bayna_textbook_v4u08_017',
      'bayna_textbook_v4u08_018',
      'bayna_textbook_v4u08_019',
      'editorial_crafts_20261025_046',
      'bayna_textbook_v4u08_021',
      'l4independent_20261025_a_045',
      'bayna_textbook_v4u08_023',
      'bayna_textbook_v4u08_024',
      'bayna_textbook_v4u08_025',
      'l4u10_008',
      'l3u16_007',
      'bayna_textbook_v4u08_028',
      'l3u16_005',
      'l2u06_017',
      'bayna_textbook_v4u08_031',
      'bayna_textbook_v4u08_032',
      'bayna_textbook_v4u08_033',
      'bayna_textbook_v4u08_034',
      'l3u05_008',
      'demo0',
      'bayna_textbook_v4u08_037',
      'bayna_textbook_v4u08_038',
      'l3u06_005',
      'l2u05_002',
      'bayna_textbook_v4u08_041',
      'bayna_textbook_v4u08_042',
      'bayna_textbook_v4u08_043',
      'bayna_textbook_v4u08_044',
      'bayna_textbook_v4u08_045',
      'bayna_textbook_v4u08_046',
      'l4u13_013',
      'ind_adjective_context_20261025_172',
      'l4draft02_016',
      'bayna_textbook_v4u08_050',
    ];
    final exact = [
      'أحكام',
      'الآدابِ',
      'إدارة',
      'الإرْشادِ',
      'أزاحَ',
      'اِشْتَرَكَ',
      'أَصْدَرَ',
      'الإصلاحِ',
      'الإفْتاءِ',
      'الإقليميّةِ',
      'الانتِعَاشُ',
      'البُحوثِ',
      'البِدَعِ',
      'بَرْنامَجِ',
      'البُلوغِ',
      'بَليغٌ',
      'التأسِيسيّ',
      'التّبرُّجِ',
      'تَعَلَّقَ / تتعلَّقُ',
      'تَحذيرُ',
      'تَدَرَّجَ / يَتَدَرّجُ',
      'تَعريفٌ',
      'تَلَقّى',
      'حَازَ / يَحوزُ',
      'خُرافَةُ',
      'خُصوم',
      'خَواطِرُ',
      'دَحَضَ / يَدْحَضُ',
      'ذِكرياتُ',
      'رَئيس',
      'صَلْب',
      'فتاوى',
      'فَقيهٌ',
      'قَوْميّة',
      'كاتِبٌ',
      'كِبارِ',
      'مُؤَلَّفات',
      'مباحِثُ',
      'مُتَخَصِّصينَ',
      'مُحاضَرات',
      'مَزاعِم',
      'المَسيحُ',
      'مَعْهَدِ',
      'مفْتي',
      'مُفَوّهٌ',
      'مَلِك',
      'مُناظَرات',
      'مَنْشورات',
      'نَقْدِ',
      'هِدايَة',
    ];
    for (var i = 0; i < expected.length; i++) {
      final card = unit.singleWhere((w) => w.id == expected[i]);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['source_type'] == 'print_textbook_index_position' &&
            r['book'] == 4 &&
            r['part'] == 1 &&
            r['chapter'] == 8,
      );
      expect(ref['printed_headword'], exact[i]);
      expect(ref['printed_glossary_position'], i + 1);
      expect(ref['index'], 36 + i);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 219);
      expect(ref['printed_lesson_page'], 169);
      expect(ref['pdf_lesson_page'], 187);
    }
    final refs = unit
        .expand((w) => w.bookReferences)
        .where(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['part'] == 1 &&
              r['chapter'] == 8,
        );
    expect(
      refs.map((r) => r['printed_glossary_position']),
      unorderedEquals(List.generate(50, (i) => i + 1)),
    );
    expect(
      unit
          .singleWhere((w) => w.id == 'bayna_scan_v1_144')
          .bookReferences
          .any((r) => r['book'] == 3 && r['chapter'] == 2),
      isTrue,
    );
  });
}
