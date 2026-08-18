import 'dart:ui';

abstract final class AppConstants {
  static const String appName = 'Total Cuadreras 2.0';
  static const String apiBaseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: 'http://localhost:8000',
  );
  static const Color primaryColor = Color(0xFF7B2D26);
}