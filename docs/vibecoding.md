# Vibecoding con OpenCode

Guía para trabajar con IA como asistente de desarrollo en este proyecto (dos programadores en paralelo).

## Contrato con la IA
Antes de modificar código, la IA consulta:
1. `AGENTS.md`
2. `docs/arquitectura.md`
3. `docs/modelo-datos.md`
4. `docs/api.md` (si la tarea implica API)
5. `docs/frontend.md` (si la tarea implica Flutter)

Si un pedido contradice la arquitectura, se señala **antes** de realizar cambios estructurales.

## División del trabajo
- Programador A → Backend / base de datos / API.
- Programador B → Flutter / UI / UX.
- Trabajar por **features verticales** (backend + frontend de la misma feature en paralelo), no por capas durante meses.
- Cada uno trabaja en su propia rama (`feature/*`) y mergea a `develop` vía PR con revisión cruzada.

## Sesión típica de OpenCode
1. `Plan` → lee AGENTS.md y docs, propone el plan sin tocar código.
2. `Build` → implementa una tarea pequeña y verificable.
3. `Review` (`/review`) → revisa git diff, arquitectura, tests y errores sin modificar código.
4. `/test` → ejecuta los tests correspondientes.
5. Commit claro (`feat:`, `fix:`, ...).

## Reglas para la IA
1. Leer la documentación antes de modificar código.
2. Respetar la arquitectura existente.
3. No cambiar framework/librería importante sin autorización.
4. No introducir patrones arquitectónicos nuevos sin justificación.
5. No duplicar funcionalidades existentes.
6. No modificar archivos fuera del alcance.
7. Agregar tests cuando corresponda.
8. Respetar convenciones de nombres.
9. Verificar compilación y ejecutar tests antes de dar por terminada una tarea.
10. Informar archivos modificados, creados, comportamiento agregado y riesgos.
11. No construir cientos de archivos de una vez: cada tarea pequeña y verificable.
12. No modificar modelos por iniciativa propia.
13. No editar migraciones ya aplicadas en producción.

## Flujo de una feature
```
FEATURE
  ├─ BACKEND  (OpenCode A: modelo → migración → serializer → endpoint → tests)
  └─ FLUTTER  (OpenCode B: modelo → repository → pantalla → tests)
        ↓
   GitHub (feature/* → PR → REVIEW IA → REVIEW HUMANO → merge a develop)
```

## Comandos y skills disponibles
- `/analyze` — análisis de arquitectura sin modificar código.
- `/feature` — implementa una feature pequeña.
- `/test` — corre los tests correspondientes.
- `/review` — revisa el diff sin modificar código.
- Skills: `backend`, `flutter`, `testing`, `database`.

## Lo que NO hacer
- "Haceme todo Total Cuadreras" (pérdida de control arquitectónico).
- Que dos IAs modifiquen el mismo archivo simultáneamente.
- Que una IA cambie la arquitectura de forma implícita: los cambios centrales (modelos, API, estructura, AGENTS.md) se coordinan y se documentan antes.
- Dejar marcadores de conflicto (`<<<<<<<`) en el código.
