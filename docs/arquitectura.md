# Arquitectura

## Visión general

**Total Cuadreras 2.0** es un **monolito modular**: un solo backend Django que expone una API REST consumida por Flutter (Web primero, Mobile después). Sin microservicios, sin React/Vite, sin dos frameworks frontend.

```
                 TOTAL CUADRERAS 2.0
                          │
        ┌─────────────────┴─────────────────┐
        │                                   │
   Flutter Web                     Flutter Mobile (futuro)
        │                                   │
        └──────────────┬────────────────────┘
                       │  HTTPS · REST · JSON · JWT
                       │
              DJANGO + DRF  (monolito modular)
                       │
                  PostgreSQL
```

## Stack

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

## Backend

- Monolito modular con apps por dominio en `backend/apps/`:
  `usuarios`, `geografia`, `lugares`, `eventos`, `carreras`, `caballos`, `personas`, `contenido`, `configuracion`, `auditoria`.
- La app `personas` agrupa `Jockey`, `Propietario`, `Cuidador` y `Stud` como entidades independientes.
- Configuración del proyecto en `backend/config/` (settings, urls, api_urls).
- Estados deportivos y de moderación **separados** (nunca mezclarlos).
- Los feature flags viven en backend (`apps.configuracion`). Nunca hardcodear decisiones en Flutter.
- La seguridad real siempre en backend. Flutter solo refleja lo que el backend permite.

## Frontend

Estructura por features en `frontend/lib/`:

```
lib/
├── app/          # TotalCuadrerasApp, tema, inyección
├── core/         # constantes, errores, network (dio), utils
├── features/     # caballos, eventos, carreras, ... cada uno con data/domain/presentation
├── presentation/ # layouts, widgets y screens globales
├── domain/       # entidades, repositorios abstractos, casos de uso
├── data/         # models, repositories, services, mocks
├── routing/      # go_router
└── shared/       # widgets y utilidades reutilizables
```

Reglas: separación presentation/application/domain/data; sin lógica de negocio en widgets; sin llamadas HTTP directas desde widgets (siempre vía service/repository); sin duplicar modelos ni servicios entre Web y Mobile.

## Anti-sobreingeniería

Prohibido salvo justificación real: microservicios, Kubernetes, Kafka, event sourcing, CQRS completo, demasiadas capas abstractas. Docker solo Django + PostgreSQL; agregar Redis/Celery/etc. únicamente cuando resuelvan una necesidad concreta.

## Escalabilidad

Diseñado para crecer de 100 a 100.000+ eventos sin reescribir. Prioridad: correctitud → mantenibilidad → seguridad → observabilidad → (recién después) caché/índices/async.
