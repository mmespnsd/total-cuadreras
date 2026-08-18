# AGENTS.md — Total Cuadreras 2.0

Este archivo es el manual operativo para las IAs (OpenCode y otras) y los dos programadores del proyecto.

## Proyecto

**Total Cuadreras 2.0**: plataforma para centralizar información de carreras de caballos cuadreras (eventos, carreras, caballos, jockeys, dueños, studs, cuidadores, lugares, resultados, videos e historial).

La entidad central del dominio es **el caballo**: cada participación construye automáticamente su historial deportivo.

## Stack (no cambiar sin autorización)

| Capa | Tecnología |
|---|---|
| Backend | Python + Django + Django REST Framework |
| Base de datos | PostgreSQL |
| Autenticación | SimpleJWT (access + refresh) |
| Filtros | django-filter |
| Tests backend | pytest + pytest-django |
| Frontend | Flutter + Dart (Web primero, Mobile después) |
| Estado Flutter | Riverpod |
| HTTP Flutter | dio |
| Routing Flutter | go_router |

Prohibido: microservicios, React, Vite, Kubernetes, Kafka, event sourcing, CQRS completo, SQLite en producción. Monolito modular.

## Arquitectura

- Backend monolito modular con apps por dominio: `usuarios`, `geografia`, `lugares`, `eventos`, `carreras`, `caballos`, `personas`, `contenido`, `configuracion`, `auditoria`.
- Frontend Flutter con estructura por features: `app`, `core`, `features`, `presentation`, `domain`, `data`, `routing`, `shared`.
- Las configuraciones globales (feature flags) viven en backend. Nunca hardcodear decisiones en Flutter.
- La seguridad real siempre en backend. Flutter solo refleja lo que el backend permite.

## Antes de modificar código

1. Leer `docs/arquitectura.md`
2. Leer `docs/modelo-datos.md`
3. Leer `docs/api.md` cuando la tarea implique API
4. Leer `docs/frontend.md` cuando la tarea implique Flutter
5. Leer `docs/vibecoding.md`

Si un pedido contradice la arquitectura, **señalarlo antes** de hacer cambios estructurales.

## Reglas de implementación

1. No cambiar framework ni librería importante sin autorización.
2. No introducir patrones arquitectónicos nuevos sin justificación.
3. No duplicar funcionalidades existentes.
4. No modificar archivos fuera del alcance de la tarea.
5. Agregar tests cuando corresponda.
6. Respetar convenciones de nombres.
7. Verificar compilación y ejecutar tests relevantes antes de dar una tarea por terminada.
8. Informar qué archivos modificó, qué archivos creó, el comportamiento agregado y riesgos/impactos.
9. No construir cientos de archivos de una sola vez. Cada tarea es pequeña y verificable.
10. No modificar modelos por iniciativa propia.
11. No editar migraciones ya aplicadas en producción (generar nuevas migraciones).
12. Mantener el proyecto ejecutable en todo momento.

## Regla de negocio inamovible

Un usuario común **nunca** puede crear eventos cuando la flag `permitir_eventos_usuario` está deshabilitada, ni forzar `estado = PUBLICADO`. El backend valida: autenticación → flag global → permiso → datos → estado del proceso. Los estados los controla siempre el backend.

## Git

- Ramas: `main`, `develop`, `feature/*`, `fix/*`, `refactor/*`. No trabajar sobre `main`.
- Commits claros: `feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`.
- Nunca subir: `.env`, secretos, tokens, bases locales, archivos temporales.
- Nunca dejar marcadores de conflicto (`<<<<<<<`, `=======`, `>>>>>>>`) en el código.
- No trabajar dos personas sobre el mismo archivo simultáneamente.

## Commands útiles

- Backend: `cd backend && ../.venv/Scripts/python manage.py ...` (Windows) / `python manage.py ...` (Linux/Mac)
- Tests backend: `cd backend && pytest`
- Tests Flutter: `cd frontend && flutter test`
- Lint Flutter: `cd frontend && flutter analyze`
- DB local: `docker compose up -d db` (PostgreSQL en `127.0.0.1:55432`)

## Criterio de tarea terminada

El código compila, los tests correspondientes pasan, no se rompió nada existente, la documentación relevante está actualizada y la arquitectura sigue siendo consistente.