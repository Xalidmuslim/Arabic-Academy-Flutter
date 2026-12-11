import 'dart:convert';
import 'dart:io';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  test('Fourth-level unit 14 keeps the original cards and printed order', () {
    final manifest = jsonDecode(
      File('assets/data/corpus_manifest.json').readAsStringSync(),
    );
    final words = decodeAndMergeCorpora(
      (manifest['files'] as List)
          .map((path) => File(path as String).readAsStringSync())
          .toList(),
    );
    final unit = filterWordsByChapter(words, 4, 14);
    final expected = [
      ('bayna_textbook_v4u14_001', 'اتقى / يتّقي'),
      ('bayna_textbook_v4u14_002', 'أَذَاقَ'),
      ('bayna_print43_20261207_005', 'ارْتَبَطَ / يَرْتَبِطُ'),
      ('bayna_textbook_v4u14_004', 'ارْتَضَى / يَرْتَضي'),
      ('bayna_print45_20261207_002', 'اسْتَخْلَفَ / يَسْتَخْلِفُ'),
      ('bayna_print51_20261207_006', 'الاعْتِداءُ'),
      ('bayna_textbook_v4u14_007', 'الأَلْبابِ'),
      ('bayna_scan_20261114_011', 'أَلْهَمَ'),
      ('ind_adjective_context_20261025_040', 'آمِنٌ'),
      ('l2u13_025', 'انْتَمى / يَنْتَمي'),
      ('bayna_print37_20261206_009', 'أُوْلَئِكَ'),
      ('bayna_textbook_v4u14_012', 'أُوْلِي'),
      ('l2u12_031', 'تطلّعَ / يَتَطَلّعُ'),
      ('l3u09_019', 'تَقْوَى'),
      ('bayna_textbook_v4u14_015', 'خُطْبَة'),
      ('bayna_textbook_v3u08_025', 'خُلفاءَ'),
      ('bayna_textbook_v4u14_017', 'دَوافِعُ'),
      ('bayna_textbook_v4u14_018', 'رادِعَةً'),
      ('bayna_textbook_v4u14_019', 'رَغَد'),
      ('l2u16_027', 'صِيانَة'),
      ('editorial_emotional_20261025_011', 'طُمَأْنينَة'),
      ('bayna_textbook_v4u14_022', 'عَكّرَ / يُعَكِّرُ'),
      ('bayna_textbook_v4u14_023', 'فُجُور'),
      ('bayna_textbook_v4u14_024', 'فَرْد'),
      ('l1u4_007', 'لِباسَ'),
      ('bayna_textbook_v4u14_026', 'مُتَعَمِّد'),
      ('bayna_textbook_v4u14_027', 'مُخِلٍّ'),
      ('ind_adjective_context_20261025_073', 'مُسْتَقِرّة'),
      ('bayna_textbook_v4u14_029', 'مكّن / يُمَكِّنُ'),
      ('ind_noun_education_20261025_046', 'مفهوم'),
      ('bayna_textbook_v4u14_031', 'مَنّ'),
      ('bayna_textbook_v4u14_032', 'مُهْتَدي'),
      ('bayna_textbook_v4u14_033', 'نَزْعَة'),
      ('bayna_textbook_v4u14_034', 'هُداة'),
      ('bayna_textbook_v4u14_035', 'وَداع'),
    ];
    bool verified(Map<String, dynamic> ref) =>
        ref['source_type'] == 'print_textbook_index_position' &&
        ref['book'] == 4 &&
        ref['part'] == 2 &&
        ref['chapter'] == 14;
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
      expect(ref['printed_lesson_page'], 355);
      expect(ref['pdf_lesson_page'], 139);
    }
  });
}
