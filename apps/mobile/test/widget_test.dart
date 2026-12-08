import 'package:flutter_test/flutter_test.dart';
import 'package:suhaya/main.dart';

void main() {
  testWidgets('Suhaya opens the patient home preview', (tester) async {
    await tester.pumpWidget(const SuhayaApp());
    expect(find.text('suhaya'), findsOneWidget);
    expect(find.text('A beautiful chapter is unfolding.'), findsOneWidget);
    expect(find.text('24'), findsOneWidget);
  });

  testWidgets('patient can navigate to the records tab', (tester) async {
    await tester.pumpWidget(const SuhayaApp());
    await tester.tap(find.text('Records'));
    await tester.pumpAndSettle();
    expect(find.text('Your records, together.'), findsOneWidget);
  });
}
