---
description: Ejecuta los tests correspondientes a lo que cambió (backend y/o Flutter).
---

Ejecutá los tests del proyecto según lo que cambió en esta sesión.

1. Si hubo cambios en `backend/`:
   - Lint: `cd backend && ruff check apps config && black --check apps config`
   - Tests: `cd backend && ../.venv/Scripts/python -m pytest` (Windows) o `pytest` (Linux/Mac)
   - Migraciones pendientes: `python manage.py makemigrations --check --dry-run`
2. Si hubo cambios en `frontend/`:
   - `cd frontend && flutter analyze`
   - `cd frontend && flutter test`
3. Informá el resultado de cada comando y si algo falla, corregilo antes de reportar tarea terminada.

$ARGUMENTS