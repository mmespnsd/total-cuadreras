# Seguridad

La seguridad real se implementa siempre en backend. Flutter solo refleja lo que el backend permite.

## Lineamientos (desde el inicio)
- Validación en backend (nunca confiar solo en validaciones de Flutter).
- Permisos por endpoint (roles ADMINISTRADOR / EDITOR / USUARIO).
- Autenticación JWT segura (SimpleJWT; access corto, refresh largo).
- CORS restringido en producción.
- Rate limiting en endpoints sensibles (`DEFAULT_THROTTLE_RATES`: anon 100/h, user 1000/h).
- Validación de archivos/imágenes (tipo, tamaño, extensión, contenido). Storage externo planificado para el futuro.
- Validación de URLs (ej. videos).
- Protección contra inyección SQL (ORM) y XSS.
- Manejo correcto de secretos: solo en `.env` / variables de entorno, nunca en el repositorio.
- Headers de seguridad y HTTPS en producción (ver `backend/config/settings.py`).
- Control de acceso por rol y control de estados de moderación.

## Feature flags
Las configuraciones globales viven en backend (`apps.configuracion`). Aunque un cliente manipule la app o llame directo al endpoint, no puede crear eventos si `permitir_eventos_usuario` está deshabilitada.

## Flujo de validación de creación de eventos
`autenticación → flag global → permiso → datos → estado del proceso`. Los estados los controla siempre el backend. El usuario no puede fijar `estado = PUBLICADO`.

## Datos
- Secretos fuera del repo: `.env`, `*.pem`, `*.key` en `.gitignore`.
- En producción: `DEBUG=False`, `SECURE_SSL_REDIRECT`, `HSTS`, cookies seguras, `SECURE_PROXY_SSL_HEADER`.
