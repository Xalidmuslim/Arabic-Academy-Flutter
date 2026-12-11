import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 7 links all thirty-three original positions', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 7);
    final expected = <String>[
      'l4draft08_005',
      'bayna_scan_v1_093',
      'bayna_scan_v1_193',
      'bayna_print49_20261207_005',
      'bayna_scan_v1_524',
      'bayna_scan_v1_569',
      'bayna_print32_20261206_018',
      'bayna_print35_20261206_026',
      'bayna_textbook_v4u07_009',
      'l4independent_20261025_a_041',
      'bayna_textbook_v4u07_011',
      'l2u08_016',
      'bayna_textbook_v4u07_013',
      'l3u01_002',
      'bayna_textbook_v4u07_015',
      'bayna_textbook_v4u07_016',
      'bayna_textbook_v4u07_017',
      'bayna_textbook_v2u03_041',
      'bayna_textbook_v4u07_019',
      'bayna_textbook_v4u07_020',
      'bayna_textbook_v4u07_021',
      'ind_noun_environment_20261026_060',
      'bayna_textbook_v4u07_023',
      'l2u07_001',
      'bayna_textbook_v4u07_025',
      'bayna_textbook_v4u07_026',
      'bayna_textbook_v4u07_027',
      'bayna_textbook_v4u07_028',
      'bayna_textbook_v4u07_029',
      'bayna_textbook_v4u07_030',
      'l2u07_007',
      'bayna_textbook_v4u07_032',
      'bayna_textbook_v4u07_033',
    ];
    final exact = <String>[
      'أَثَرِ',
      'أَحْصى / يُحْصَى',
      'إرسالِ',
      'اسْتَهوَى',
      'أفكارُ',
      'أقوام',
      'الإِنْجيلِ',
      'أوجَدَ',
      'بذل / يَبْذُلْ',
      'تَحريفٍ',
      'تعبُّد',
      'جُهودٌ',
      'حَبّبَ / يُحَبِّبُ',
      'خالِدَة',
      'راغِبَة',
      'سَماوِيّ',
      'صَدَرَ / يَصْدُرُ',
      'عادَ / يَعودُ',
      'فاقَ / يَفوقُ',
      'فَتْح',
      'فِكْر',
      'قِمّة',
      'كافّةً',
      'لِسانَ (لغة)',
      'مُسْتَوْدَعَ',
      'مَضْرِب',
      'مُطالِبَةً',
      'مفاخر',
      'مُنَزّل',
      'نَبَغَ',
      'نَحْو',
      'نَشْأة',
      'هَكَذا',
    ];
    for (var i = 0; i < expected.length; i++) {
      final card = unit.singleWhere((w) => w.id == expected[i]);
      final ref = card.bookReferences.singleWhere(
        (r) =>
            r['source_type'] == 'print_textbook_index_position' &&
            r['book'] == 4 &&
            r['part'] == 1 &&
            r['chapter'] == 7,
      );
      expect(ref['printed_headword'], exact[i]);
      expect(ref['printed_glossary_position'], i + 1);
      expect(ref['index'], 36 + i);
      expect(ref['printed_glossary_page'], 201);
      expect(ref['pdf_glossary_page'], 219);
      expect(
        ref['printed_lesson_page'],
        i == 6 || i == 9 || i == 10 ? null : (i == 31 ? 166 : 147),
      );
      expect(
        ref['pdf_lesson_page'],
        i == 6 || i == 9 || i == 10 ? null : (i == 31 ? 184 : 165),
      );
    }
    final refs = unit
        .expand((w) => w.bookReferences)
        .where(
          (r) =>
              r['source_type'] == 'print_textbook_index_position' &&
              r['book'] == 4 &&
              r['part'] == 1 &&
              r['chapter'] == 7,
        );
    expect(
      refs.map((r) => r['printed_glossary_position']),
      unorderedEquals(List.generate(33, (i) => i + 1)),
    );
    expect(unit.length, 68);
    final demanded = unit.singleWhere(
      (w) => w.id == 'bayna_textbook_v4u07_027',
    );
    expect(demanded.arabic, 'مُطَالِبَةٌ');
    final racket = words.singleWhere(
      (w) => w.id == 'editorial_sports_20261026_075',
    );
    expect(racket.arabic, 'مِضْرَبٌ');
    expect(
      unit.any(
        (w) =>
            w.id == 'l3u14_004' &&
            w.bookReferences.any(
              (ref) =>
                  ref['printed_glossary_position'] == 30 &&
                  ref['book'] == 4 &&
                  ref['chapter'] == 7,
            ),
      ),
      isFalse,
    );
  });
}
