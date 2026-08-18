---
name: flutter
description: Use when implementing frontend tasks in Flutter and Dart for Total Cuadreras. Covers Riverpod, dio, go_router, screens, widgets, responsive and feature structure.
---

# Skill: Flutter

## Contexto
Frontend único para Web (primero) y Mobile (después), consumiendo la misma API REST. Estructura por features en `frontend/lib/`: `app`, `core`, `features`, `presentation`, `domain`, `data`, `routing`, `shared`.

## Stack
- Estado: Riverpod (`flutter_riverpod`).
- HTTP: `dio` centralizado en `core/network`.
- Routing: `go_router` (URLs compartibles en Web).
- No usar Bloc/Provider/Http package.

## Antes de codear
1. Leer `docs/frontend.md` y `docs/vibecoding.md`.
2. Leer `docs/api.md` para conocer los endpoints.

## Convenciones
- Cada feature tiene `data/` (models, repositories, services, mocks), `domain/` (entities, repositorios abstractos) y `presentation/` (screens/widgets).
- No mezclar lógica de negocio con widgets. No llamar HTTP desde widgets: siempre a través de service/repository.
- No duplicar modelos ni servicios entre Web y Mobile.
- La seguridad la decide el backend: Flutter solo refleja lo que la API permite (feature flags incluidos).
- Mientras el backend no exista, usar datos mock en los repositories (interfaz abstracta).
- Diseño responsive: Web (pantallas grandes, mouse, teclado, URLs) y Mobile (táctil).

## Verificación
- `cd frontend && flutter analyze`
- `cd frontend && flutter test`
- `cd frontend && flutter build web`