import 'package:bayna_dictionary/main.dart';
import 'package:bayna_dictionary/ui/dictionary_shell.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

Word referenceWord(String id, int book, int chapter, {bool verified = true}) => Word(
  id, 'كَلِمَةٌ $id', 'مَعْنًى $id', const [], const [], const ['اِسْمٌ'],
  const [], const [], '', const [], bookReferences: [
    {'book': book, 'chapter': chapter, 'index': 1,
      if (verified) 'source_type': 'print_textbook_index_position',
      if (verified) 'printed_glossary_position': 1},
  ],
);

void main() {
  setUp(() => SharedPreferences.setMockInitialValues({}));


  testWidgets('Unverified topic links appear only in the extra section', (tester) async {
    await tester.pumpWidget(DictionaryApp(previewWords: [
      referenceWord('verified', 1, 1),
      referenceWord('extra', 1, 1, verified: false),
      referenceWord('other', 2, 1),
    ]));
    await tester.pumpAndSettle();
    await tester.tap(find.byKey(const Key('volume-1')));
    await tester.pumpAndSettle();
    expect(find.text('Тема 1 · 1 слов'), findsOneWidget);
    await tester.tap(find.byKey(const Key('chapter-1-1')));
    await tester.pumpAndSettle();
    expect(find.text('كَلِمَةٌ verified'), findsOneWidget);
    expect(find.text('كَلِمَةٌ extra'), findsNothing);
    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    final extras = find.byKey(const Key('all-words-tile'));
    expect(tester.getTopLeft(extras).dy,
        greaterThan(tester.getTopLeft(find.byKey(const Key('volume-2'))).dy));
    await tester.tap(extras);
    await tester.pumpAndSettle();
    expect(find.text('Дополнительные слова'), findsOneWidget);
    expect(find.text('كَلِمَةٌ extra'), findsOneWidget);
    expect(find.text('كَلِمَةٌ verified'), findsNothing);
    expect(find.text('Том 1 · Тема 1'), findsNothing);
  });

  testWidgets('Bottom bar has dedicated search and combined saved words', (tester) async {
    await tester.pumpWidget(DictionaryApp(previewWords: [referenceWord('a', 1, 1)]));
    await tester.pumpAndSettle();

    expect(find.byType(NavigationBar), findsOneWidget);
    expect(find.byType(NavigationDestination), findsNWidgets(3));
    expect(find.text('Поиск'), findsOneWidget);
    expect(find.text('Сохранённое'), findsOneWidget);
    await tester.tap(find.text('Поиск').last);
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('arabic-search')), findsOneWidget);
    await tester.tap(find.text('Сохранённое').last);
    await tester.pumpAndSettle();
    expect(find.text('Избранное'), findsOneWidget);
  });

  testWidgets('Volumes and topics open without replacing the offline corpus', (tester) async {
    await tester.pumpWidget(DictionaryApp(previewWords: [
      referenceWord('family', 1, 2),
      referenceWord('housing', 1, 3),
      referenceWord('advanced', 2, 1),
    ]));
    await tester.pumpAndSettle();

    expect(find.byKey(const Key('volume-list')), findsOneWidget);
    await tester.tap(find.byKey(const Key('volume-1')));
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('chapter-list')), findsOneWidget);
    await tester.tap(find.byKey(const Key('chapter-1-3')));
    await tester.pumpAndSettle();

    expect(find.byKey(const Key('dictionary-scroll-list')), findsOneWidget);
    expect(find.text('كَلِمَةٌ housing'), findsOneWidget);
    expect(find.text('كَلِمَةٌ family'), findsNothing);

    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('chapter-list')), findsOneWidget);
    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('volume-list')), findsOneWidget);
  });

  testWidgets('Arabic topic title stays visible when opening a topic', (tester) async {
    await tester.pumpWidget(DictionaryApp(previewWords: [
      referenceWord('water', 3, 14),
      referenceWord('other', 3, 15),
    ]));
    await tester.pumpAndSettle();
    await tester.tap(find.byKey(const Key('volume-3')));
    await tester.pumpAndSettle();

    const title = 'الْمَاءُ أَصْلُ الْحَيَاةِ وَسِرُّهَا';
    expect(find.text(title), findsOneWidget);
    expect(tester.widget<Text>(find.text(title)).textDirection, TextDirection.rtl);
    await tester.tap(find.byKey(const Key('chapter-3-14')));
    await tester.pumpAndSettle();
    expect(find.text(title), findsOneWidget);
    expect(find.text('Том 3 · Тема 14'), findsWidgets);
    expect(find.text('كَلِمَةٌ water'), findsOneWidget);
    expect(find.text('كَلِمَةٌ other'), findsNothing);
  });

  testWidgets('Search results find a vocalized word without switching book', (tester) async {
    await tester.pumpWidget(DictionaryApp(previewWords: [
      referenceWord('first', 1, 1),
      referenceWord('second', 2, 1),
    ]));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Поиск').last);
    await tester.pumpAndSettle();
    await tester.enterText(find.byKey(const Key('arabic-search')), 'second');
    await tester.pumpAndSettle();
    expect(find.byKey(const Key('search-results-list')), findsOneWidget);
    expect(find.text('كَلِمَةٌ second'), findsOneWidget);
    expect(find.text('كَلِمَةٌ first'), findsNothing);
  });

  testWidgets('Existing favorites and bookmarks remain accessible', (tester) async {
    SharedPreferences.setMockInitialValues({
      'dictionary_favorites': <String>['favorite'],
      'dictionary_bookmarks_v2': <String>['bookmark'],
    });
    await tester.pumpWidget(DictionaryApp(previewWords: [
      referenceWord('favorite', 1, 1), referenceWord('bookmark', 1, 1),
    ]));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Сохранённое').last);
    await tester.pumpAndSettle();
    expect(find.text('كَلِمَةٌ bookmark'), findsOneWidget);
    await tester.tap(find.text('Избранное').last);
    await tester.pumpAndSettle();
    expect(find.text('كَلِمَةٌ favorite'), findsOneWidget);
  });
}
