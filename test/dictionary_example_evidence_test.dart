import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:bayna_dictionary/core/dictionary_data.dart';
import 'package:bayna_dictionary/core/reviewed_lexicon.dart';
import 'package:bayna_dictionary/ui/dictionary_shell.dart';

const sentence = 'رَدَّ الرَّجُلُ التَّحِيَّةَ.';
const analysis = 'الرَّجُلُ: فَاعِلٌ مَرْفُوعٌ.';
const other = 'أَلْقَى الطَّالِبُ التَّحِيَّةَ.';
Map<String, dynamic> fixture({bool mismatch = false, bool withAnalysis = true,
    bool complete = true}) => {
  'schema_version': 2,
  'entries': [{
    'arabic': 'تَحِيَّةٌ',
    'definition': [{'ar': 'سَلَامٌ عِنْدَ اللِّقَاءِ.'}],
    'grammar': [{'ar': 'اِسْمٌ مُؤَنَّثٌ.'}],
    'examples': [
      {'ar': sentence, if (withAnalysis) 'i3rab_ar': [analysis],
        if (withAnalysis) 'i3rab_complete': complete},
      {'ar': other},
    ],
    'important': [{'ar': 'حَيَّا — يُحَيِّي.'}],
    'source_urls': ['https://www.arabicacademy.gov.eg/'],
    'source_review': mismatch
        ? 'source_headword_mismatch_requires_relocation'
        : 'scan_page_inspected_first_pass_pending_linguistic_proofread',
    'source_pdf_page': 21, 'source_printed_page': 17,
  }],
};

ReviewedArticle article({bool mismatch = false, bool withAnalysis = true,
    bool complete = true}) => decodeReviewedArticles(jsonEncode(
      fixture(mismatch: mismatch, withAnalysis: withAnalysis, complete: complete)
    )).values.single;

Widget reader(ReviewedArticle? reviewed) => MaterialApp(home: WordReader(
  word: const Word('greeting', 'تَحِيَّةٌ', 'سَلَامٌ عِنْدَ اللِّقَاءِ.',
    [], [], ['اِسْمٌ'], [], [sentence, other], '', []),
  reviewed: reviewed, font: 23, favorite: false, bookmarked: false,
  onFavorite: () async {}, onBookmark: () async {},
  onSpeak: () {}, onCopy: () {}, onArabicTap: (_) {},
));

void main() {
  test('Optional analysis is tied to the exact example; absent data stays absent', () {
    final a = article();
    expect(a.examples.first.i3rab, [analysis]);
    expect(a.examples.first.i3rabComplete, isTrue);
    expect(a.examples.last.i3rab, isEmpty);
    expect(article(withAnalysis: false).examples.first.i3rab, isEmpty);
    expect(article(complete: false).examples.first.i3rabComplete, isFalse);
  });

  test('Disputed attribution does not expose a printed or PDF page', () {
    expect(article().sourcePrintedPage, 17);
    expect(article().sourcePdfPage, 21);
    expect(article(mismatch: true).sourcePrintedPage, isNull);
    expect(article(mismatch: true).sourcePdfPage, isNull);
  });

  test('Reject non-Arabic analysis instead of presenting it as reviewed', () {
    final root = fixture();
    final entry = (root['entries'] as List).single as Map;
    (entry['examples'] as List).first['i3rab_ar'] = ['ошибка'];
    expect(() => decodeReviewedArticles(jsonEncode(root)), throwsFormatException);
  });

  testWidgets('Example analysis and sources are independently collapsed', (tester) async {
    await tester.pumpWidget(reader(article()));
    await tester.pump();
    final toggle = find.byKey(const ValueKey('i3rab-greeting-0'));
    await tester.scrollUntilVisible(toggle, 150,
      scrollable: find.byType(Scrollable).first);
    expect(toggle, findsOneWidget);
    expect(find.byKey(const ValueKey('i3rab-greeting-1')), findsNothing);
    expect(find.text(analysis), findsNothing);
    await tester.tap(toggle);
    await tester.pump();
    expect(find.text(analysis), findsOneWidget);
    await tester.tap(toggle);
    await tester.pump();
    expect(find.text(analysis), findsNothing);
    final sources = find.byKey(const ValueKey<String>('detail-greeting-09'));
    await tester.scrollUntilVisible(sources, 150,
      scrollable: find.byType(Scrollable).first);
    expect(find.text('https://www.arabicacademy.gov.eg/'), findsNothing);
    await tester.tap(sources);
    await tester.pump();
    expect(find.textContaining('Печатная страница: 17'), findsOneWidget);
    expect(find.text('https://www.arabicacademy.gov.eg/'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('Legacy cards without reviewed data gain no invented sources or analysis',
      (tester) async {
    await tester.pumpWidget(reader(null));
    await tester.pump();
    expect(find.byKey(const ValueKey('i3rab-greeting-0')), findsNothing);
    expect(find.byKey(const ValueKey<String>('detail-greeting-09')), findsNothing);
  });
}
