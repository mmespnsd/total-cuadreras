# Frontend (Flutter)

## Stack
- Flutter + Dart, Web primero, Mobile después (misma base de código).
- Estado: Riverpod (`flutter_riverpod`).
- HTTP: `dio` centralizado.
- Routing: `go_router` (URLs compartibles en Web).

## Estructura de `frontend/lib/`

```
app/          # TotalCuadrerasApp, tema, inyección de dependencias
core/         # constantes, errores, network (dio), utils
features/     # una carpeta por feature (caballos, eventos, carreras, ...)
  <feature>/data/          # models, repositories, services, mocks
  <feature>/domain/        # entities, repositorios abstractos, casos de uso
  <feature>/presentation/  # screens, widgets
presentation/ # layouts y pantallas globales (home, admin)
domain/       # entidades y repositorios abstractos compartidos
data/         # models, repositories y services globales
routing/      # app_router.dart (go_router)
shared/       # widgets y utilidades reutilizables
```

## Reglas
1. Separar presentation / application / domain / data. No mezclar lógica de negocio con widgets.
2. No llamar HTTP directamente desde widgets: siempre a través de service/repository.
3. No duplicar modelos ni servicios entre Web y Mobile.
4. La seguridad la decide el backend: Flutter solo refleja lo que la API permite (incluidos feature flags).
5. Mientras el backend no exista, usar datos mock a través de repositorios abstractos.
6. Diseñar para Web (pantallas grandes, mouse, teclado, URLs compartibles, responsive, accesibilidad) y Mobile (pantallas pequeñas, táctil, rendimiento).

## Pantallas iniciales (Web pública)
Inicio (orientado a actividad: buscar caballo, próximos eventos, eventos recientes, últimos resultados, accesos rápidos), Eventos, Detalle de evento, Detalle de carrera, Buscar caballo, Perfil de caballo, Jockeys, Studs, Propietarios, Cuidadores, Lugares, Resultados.

## Panel administrativo (Flutter Web)
Dashboard, Eventos, Carreras, Caballos, Jockeys, Studs, Propietarios, Cuidadores, Lugares, Videos, Usuarios, Moderación, Configuración. No depender solo de Django Admin.

## Verificación
- `flutter analyze`
- `flutter test`
- `flutter build web`
