import 'package:flutter/material.dart';

import '../core/constants/app_constants.dart';
import '../routing/app_router.dart';

class TotalCuadrerasApp extends StatelessWidget {
  const TotalCuadrerasApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp.router(
      title: AppConstants.appName,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: AppConstants.primaryColor),
        useMaterial3: true,
      ),
      routerConfig: appRouter,
    );
  }
}