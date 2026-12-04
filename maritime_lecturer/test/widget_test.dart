// This is a basic Flutter widget test for Maritime Lecturer app.

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:maritime_lecturer/main.dart';

void main() {
  testWidgets('App loads and shows initial message', (WidgetTester tester) async {
    // Build our app and trigger a frame.
    await tester.pumpWidget(const MaritimeLecturerApp());

    // Verify the app title appears
    expect(find.text('Maritime Lecturer'), findsOneWidget);

    // Verify initial lecturer message appears
    expect(
      find.text('Good day, Cadet. I am your Maritime Engineering Lecturer.'),
      findsOneWidget,
    );

    // Verify subject dropdown exists
    expect(find.byType(DropdownButtonFormField<String>), findsOneWidget);
  });

  testWidgets('Can type in text field', (WidgetTester tester) async {
    await tester.pumpWidget(const MaritimeLecturerApp());

    // Find the text field and enter text
    await tester.enterText(find.byType(TextField), 'Test question');

    // Verify text was entered
    expect(find.text('Test question'), findsOneWidget);
  });
}