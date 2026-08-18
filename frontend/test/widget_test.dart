import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'package:total_cuadreras/app/app.dart';

void main() {
  testWidgets('La app renderiza la pantalla inicial', (WidgetTester tester) async {
    await tester.pumpWidget(const ProviderScope(child: TotalCuadrerasApp()));
    await tester.pumpAndSettle();

    expect(find.text('Total Cuadreras'), findsOneWidget);
  });
}