# API

Base: `/api/v1/`. Formato JSON. Autenticación JWT (SimpleJWT). Paginación por número de página (default `PAGE_SIZE=20`).

## Autenticación

| Método | Endpoint | Descripción |
|---|---|---|
| POST | `/api/v1/auth/login/` | Emite `access` + `refresh` |
| POST | `/api/v1/auth/refresh/` | Renueva `access` con `refresh` |
| POST | `/api/v1/auth/verify/` | Valida un token |
| GET | `/api/v1/auth/me/` | Perfil del usuario autenticado (a implementar) |

Login usa `TokenObtainPairView` con `username`/`password`. El modelo de usuario es custom (`apps.usuarios.Usuario`).

## Recursos (FASE 3 — por implementar)

CRUD + búsqueda + filtros + ordenamiento + paginación en:

- `/api/v1/eventos/`, `/api/v1/eventos/{id}/`
- `/api/v1/carreras/`, `/api/v1/carreras/{id}/`
- `/api/v1/caballos/`, `/api/v1/caballos/{id}/`
- `/api/v1/caballos/{id}/historial/`, `/api/v1/caballos/{id}/estadisticas/`
- `/api/v1/jockeys/`, `/api/v1/studs/`, `/api/v1/propietarios/`, `/api/v1/cuidadores/`
- `/api/v1/lugares/`, `/api/v1/provincias/`, `/api/v1/localidades/`
- `/api/v1/videos/`, `/api/v1/participaciones/`

### Filtros (django-filter + search + ordering)

- `GET /api/v1/eventos/?provincia=corrientes`
- `GET /api/v1/eventos/?fecha=2026-08-16`
- `GET /api/v1/caballos/?search=don%20charo`
- `GET /api/v1/carreras/?distancia=350`

La búsqueda de caballos debe ser parcial, case-insensitive, con paginación y ordenamiento; preparada para optimizarse en PostgreSQL al crecer.

## Eventos creados por usuarios

`POST /api/v1/eventos/` valida en este orden:
1. autenticación;
2. flag global `permitir_eventos_usuario`;
3. permiso;
4. datos válidos.

El usuario **nunca** puede fijar `estado = PUBLICADO`; el backend controla los estados y la moderación. El evento queda `moderacion=PENDIENTE`, `estado=BORRADOR`. El administrador aprueba/rechaza/edita/solicita correcciones/elimina.

## Permisos por rol

| Acción | ADMINISTRADOR | EDITOR | USUARIO |
|---|---|---|---|
| Consultar | ✅ | ✅ | ✅ |
| Crear/editar/eliminar eventos | ✅ | ✅ (sin moderar) | ⛔ salvo flag |
| Crear carreras / cargar resultados | ✅ | ✅ | ⛔ |
| Admin caballos/jockeys/studs/propietarios/cuidadores/videos | ✅ | ✅ | ⛔ |
| Moderar/aprobar/rechazar | ✅ | ⛔ | ⛔ |
| Configuración global / usuarios | ✅ | ⛔ | ⛔ |

## Configuración pública

`GET /api/v1/configuracion/publica/` expone flags (ej. `permitir_eventos_usuario`) para que Flutter muestre/oculte UI. La seguridad real la hace siempre el backend.

## Convenciones

- Errores: estructura estándar DRF (`detail`, `non_field_errors`, errores por campo).
- No devolver datos innecesarios en endpoints de detalle (perfil de caballo sin listados pesados en el mismo response).
- `tiempo` de participaciones siempre numérico.
- Headers de seguridad y CORS restringido en producción.
