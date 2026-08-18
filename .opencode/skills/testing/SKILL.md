---
name: testing
description: Use when writing or running tests for Total Cuadreras, backend (pytest/pytest-django) or frontend (flutter test). Also for defining test strategy.
---

# Skill: Testing

## Backend (pytest + pytest-django)
- Correr desde `backend/`: `../.venv/Scripts/python -m pytest` (Windows) o `pytest` (Linux/Mac).
- Configuración en `backend/pytest.ini` (`DJANGO_SETTINGS_MODULE = config.settings`).
- Escribir tests en `tests.py` de cada app. Usar `@pytest.mark.django_db`.
- Con `--no-cov` para correr rápido; el coverage por defecto cubre `apps`.

Casos obligatorios del feature flag de eventos:
1. Usuario NO puede crear eventos con la flag deshabilitada.
2. Usuario SÍ puede crear eventos con la flag habilitada, pero el evento queda PENDIENTE.
3. Administrador puede aprobarlo.

## Frontend (flutter test)
- Correr desde `frontend/`: `flutter test`.
- Unit tests para modelos/repositories; widget tests para screens y estados.
- `flutter analyze` antes de correr tests.

## CI
El pipeline ejecuta: ruff, black, pytest, flutter analyze, flutter test y build web. No mergear si los tests críticos fallan.