# Desarrollo

## Requisitos
- Python 3.11+ (local), Docker + Docker Desktop (para PostgreSQL 16).
- Flutter (canal stable) para el frontend.

## Puesta en marcha

### 1. Base de datos (PostgreSQL)
```bash
docker compose up -d db
```
PostgreSQL 16 en `127.0.0.1:55432` (puerto host alto para no chocar con un Postgres local). Credenciales default: `cuadreras`/`cuadreras`, base `cuadreras`.

### 2. Backend
```bash
python -m venv .venv
.venv/Scripts/pip install -r backend/requirements/dev.txt   # Windows
pip install -r backend/requirements/dev.txt                 # Linux/Mac
cd backend
../.venv/Scripts/python manage.py migrate
../.venv/Scripts/python manage.py runserver 127.0.0.1:8001
```
> El puerto 8000 puede estar ocupado por otros servicios locales; por defecto se usa 8001 para el servidor de desarrollo del proyecto. El frontend debe apuntar a la URL correspondiente (ver `AppConstants.apiBaseUrl`).

### 3. Frontend
```bash
cd frontend
flutter pub get
flutter run -d chrome          # Web
flutter test
flutter analyze
```

### Usuario admin inicial (dev)
```bash
.venv/Scripts/python backend/manage.py shell -c "from apps.usuarios.models import Usuario, Rol; u=Usuario.objects.get_or_create(username='admin', defaults={'role': Rol.ADMINISTRADOR,'is_staff':True,'is_superuser':True})[0]; u.set_password('admin123'); u.save(); print('ok')"
```

## Tests
- Backend: `cd backend && ../.venv/Scripts/python -m pytest`
- Frontend: `cd frontend && flutter test` · lint: `flutter analyze`

## CI/CD
GitHub Actions en `.github/workflows/ci.yml`. En cada PR: lint (ruff + black), tests backend (con PostgreSQL de servicio), check de migraciones, `flutter analyze`, `flutter test` y `flutter build web`.

## Convenciones
- Commits: `feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`.
- Ramas: `main`, `develop`, `feature/*`, `fix/*`, `refactor/*`.
- No subir `.env`, secretos, bases locales ni archivos temporales.
