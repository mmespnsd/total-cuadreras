# Modelo de datos

La entidad central del dominio es **el caballo**: cada participación construye automáticamente su historial deportivo.

## Diagrama entidad-relación

```
Usuario (custom: role = ADMINISTRADOR / EDITOR / USUARIO)
   │ creado_por
Provincia 1──N Localidad 1──N Lugar 1──N Evento 1──N Carrera 1──N Participacion
                                                          │        │        │        │
                                                          N        N        N        N
                                                      Caballo  Jockey    Stud   Propietario
                                                                                (Cuidador)
Caballo ──N──1 Propietario · ──N──1 Stud · ──N──1 Cuidador  (todas opcionales)
Caballo padre/madre (self-referencia opcional)

Video ──N──0..1 Evento / Carrera / Caballo  (FKs nullable: un video puede ser general)

Configuracion: clave-valor (permitir_eventos_usuario, permitir_registro_usuario, ...)
AuditLog: actor, accion, objeto, detalle, timestamp
```

## Entidades y campos

### usuarios — `Usuario`
`AbstractUser` + `role` (`ADMINISTRADOR`, `EDITOR`, `USUARIO`). Custom desde el inicio para permitir roles futuros.

### geografia — `Provincia`, `Localidad`
- `Provincia`: `nombre`, `codigo`, `activo`.
- `Localidad`: `provincia` (FK), `nombre`, `codigo`, `activo`. Única por provincia+nombre.

### lugares — `Lugar`
Pista, predio, campo, hipódromo. `nombre`, `localidad` (FK opcional), `tipo` (HIPODROMO/PISTA/PREDIO/CAMPO/OTRO), `direccion`, `latitud`, `longitud`, `descripcion`, `activo`. No asumir que toda carrera es en hipódromo oficial.

### personas — `Jockey`, `Propietario`, `Cuidador`, `Stud`
Base común: `nombre`, `slug`, `localidad` (FK opcional), `provincia` (FK opcional), `descripcion`, `activo`. `Jockey` y `Stud` con imagen; `Propietario` y `Cuidador` con teléfono. **Independientes entre sí y del caballo**: dueño ≠ stud ≠ cuidador. Datos incompletos permitidos (normalización progresiva).

### caballos — `Caballo`
`nombre`, `slug`, `sexo`, `fecha_nacimiento`, `año_nacimiento`, `color`, `padre`/`madre` (self-FK), `cuidador`/`stud`/`propietario` (FK opcionales), `foto`, `descripcion`, `activo`. **La edad siempre se calcula, nunca se almacena.** Los campos pueden faltar (fuentes históricas incompletas).

### eventos — `Evento`
`nombre`, `slug`, `fecha`, `hora`, `lugar` (FK), `descripcion`, `imagen`, `creado_por` (FK), timestamps.
- `estado`: BORRADOR / PUBLICADO / FINALIZADO / CANCELADO.
- `moderacion`: PENDIENTE / APROBADO / RECHAZADO.
Ambos separados: un evento puede ser `BORRADOR`+`PENDIENTE` o `PUBLICADO`+`APROBADO`.

### carreras — `Carrera`, `Participacion`
- `Carrera`: `evento` (FK), `numero`, `nombre`, `distancia_metros`, `premio_total`, `cuota_inscripcion`, `hora`, `estado` (PROGRAMADA/EN_CURSO/FINALIZADA/CANCELADA), `observaciones`. Única por evento+numero. Preparado para superficie, modalidad, categoria, condiciones.
- `Participacion`: `carrera` (FK), `caballo`, `jockey`, `stud`, `propietario`, `cuidador` (FKs opcionales), `numero_participante`, `peso`, `estado` (PARTICIPO/NO_PARTICIPO/RETIRADO/DESCALIFICADO), `posicion`, `tiempo` (**numérico, nunca texto libre**), `observacion`.
  **Snapshots históricos**: `nombre_caballo_snapshot`, `jockey_snapshot`, `stud_snapshot`, `propietario_snapshot`, `cuidador_snapshot`. Se rellenan automáticamente al guardar y garantizan que cambios futuros no destruyan el historial.

### contenido — `Video`
`titulo`, `url`, `plataforma`, `evento`/`carrera`/`caballo` (FKs nullable), `descripcion`, `fecha_publicacion`, `activo`. Un video puede ser general (sin asociar).

### configuracion — `Configuracion`
`clave` (única), `valor`, `descripcion`. Flags actuales: `permitir_eventos_usuario`, `permitir_registro_usuario`, `modo_mantenimiento`, `mostrar_resultados`.

### auditoria — `AuditLog`
`actor` (FK), `accion`, `objeto` (generic FK), `detalle` (JSON), `created_at`. Prioridad en contenido creado por usuarios.

## Datos imperfectos

Fuentes no estructuradas: no asumir campos presentes, no obligar a completar datos desconocidos, normalización progresiva, conservar historial, evitar duplicados, no sobrescribir sin control.
