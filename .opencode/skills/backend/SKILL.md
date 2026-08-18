---
name: backend
description: Use when implementing backend tasks in Django, DRF, PostgreSQL, JWT, permissions, or moderation for Total Cuadreras. Covers models, serializers, viewsets, filters, tests and migrations.
---

# Skill: Backend (Django + DRF)

## Contexto
Monolito modular. Apps por dominio en `backend/apps/`: `usuarios`, `geografia`, `lugares`, `eventos`, `carreras`, `caballos`, `personas`, `contenido`, `configuracion`, `auditoria`. No crear una app única.

## Antes de codear
1. Leer `docs/arquitectura.md` y `docs/modelo-datos.md`.
2. Leer `docs/api.md` si la tarea expone endpoints.
3. Leer `docs/vibecoding.md`.

## Convenciones
- Modelos en la app correspondiente; FK con `related_name` explícito y `on_delete` razonado (PROTECT para dominio crítico, SET_NULL para referencias opcionales).
- `AUTH_USER_MODEL = apps.usuarios.Usuario`. Roles: ADMINISTRADOR / EDITOR / USUARIO.
- Estados deportivos y de moderación separados (nunca mezclarlos).
- Los feature flags viven en `apps.configuracion`. Nunca hardcodear en Flutter.
- Cada cambio de modelo genera su migración; no editar migraciones ya aplicadas.
- Serializers/viewsets/vistas: seguir el patrón DRF estándar. API bajo `/api/v1/`.

## Regla de negocio inamovible
Un usuario común nunca puede crear eventos si la flag `permitir_eventos_usuario` está deshabilitada, ni forzar `estado = PUBLICADO`. El backend valida: autenticación → flag → permiso → datos → estado. Los estados los controla siempre el backend.

## Tests
- pytest + pytest-django. Archivos `tests.py` dentro de cada app.
- Cubrir al menos: modelos, serializers, permisos, endpoints, filtros, auth, moderación, configuración.

## Verificación
- `cd backend && ../.venv/Scripts/python -m pytest` (Windows) / `pytest` (Linux)
- `cd backend && ruff check apps config && black --check apps config`
- `python manage.py makemigrations --check --dry-run`