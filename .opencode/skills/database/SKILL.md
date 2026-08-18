---
name: database
description: Use when working with the PostgreSQL database for Total Cuadreras: migrations, models, docker db, queries, import of legacy data.
---

# Skill: Base de datos (PostgreSQL)

## Conexión local
- DB de desarrollo: PostgreSQL 16 vía Docker en `127.0.0.1:55432` (host con puerto 55432 para no chocar con un Postgres local del sistema).
- Levantar: `docker compose up -d db`.
- Credenciales default: usuario/contraseña `cuadreras`, base `cuadreras` (ver `.env.example`).
- `DATABASE_URL=postgresql://cuadreras:cuadreras@localhost:55432/cuadreras`.

## Reglas
- Modelos en apps por dominio; cada cambio genera su migración (`manage.py makemigrations`).
- Aplicar con `manage.py migrate`. No editar migraciones ya aplicadas en producción.
- Normalización para miles de eventos / cientos de miles de carreras / historial de participaciones. No optimizar prematuramente (sin Redis/caché hasta que sea necesario).
- Los snapshots históricos en `Participacion` garantizan inmutabilidad del historial.
- La edad del caballo se calcula, nunca se almacena.

## Importación futura
Datos del proyecto anterior (264 caballos, 47 carreras, 249 participaciones, 47 videos) como referencia funcional y fuente de datos para validar la estructura. No copiar modelos antiguos.

## Verificación
- `python manage.py makemigrations --check --dry-run` detecta migraciones faltantes.
- Migraciones aplicadas: `python manage.py showmigrations`.