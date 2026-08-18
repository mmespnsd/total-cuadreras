# Total Cuadreras 2.0

Plataforma para centralizar información de **carreras de caballos cuadreras**: eventos, carreras, caballos, jockeys, dueños, studs, cuidadores, lugares, resultados, videos e historial. La entidad central del dominio es **el caballo**: cada participación construye automáticamente su historial deportivo.

## Stack

- **Backend**: Python + Django + Django REST Framework + PostgreSQL + SimpleJWT.
- **Frontend**: Flutter + Dart (Web primero, Mobile después) con Riverpod, dio y go_router.
- **Infra**: Docker (Django + PostgreSQL), GitHub Actions (CI).

## Estructura

```
├── backend/          # Monolito modular (config/ + apps/ por dominio)
├── frontend/         # Flutter por features
├── docs/             # Arquitectura, modelo de datos, API, frontend, seguridad, desarrollo, vibecoding
├── .opencode/        # Comandos y skills para OpenCode
├── .github/          # CI
├── AGENTS.md         # Manual operativo para IAs y programadores
└── docker-compose.yml
```

## Puesta en marcha

1. `docker compose up -d db` (PostgreSQL 16 en `127.0.0.1:55432`).
2. Backend: `pip install -r backend/requirements/dev.txt` → `cd backend && ../.venv/Scripts/python manage.py migrate` → `runserver 127.0.0.1:8001`.
3. Frontend: `cd frontend && flutter pub get && flutter run -d chrome`.

Detalle completo en [docs/desarrollo.md](docs/desarrollo.md).

## Documentación

- [Arquitectura](docs/arquitectura.md)
- [Modelo de datos](docs/modelo-datos.md)
- [API](docs/api.md)
- [Frontend](docs/frontend.md)
- [Seguridad](docs/seguridad.md)
- [Desarrollo](docs/desarrollo.md)
- [Vibecoding con OpenCode](docs/vibecoding.md)

## Reglas de negocio clave

- Los feature flags viven en backend; la seguridad real siempre en backend.
- Un usuario común nunca crea eventos si la flag `permitir_eventos_usuario` está deshabilitada, ni fuerza `estado = PUBLICADO`.
- Estados deportivos y de moderación separados.
- El historial del caballo usa snapshots: los cambios futuros no alteran carreras pasadas.
