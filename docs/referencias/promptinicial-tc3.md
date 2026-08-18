Esta es una copia de un chat compartido de ChatGPT. No se añadirá a la memoria.

Informar sobre la conversación

Sí. Con dos programadores y OpenCode, yo no haría que cada uno tenga una copia distinta de la arquitectura en su cabeza. La clave va a ser que ambos trabajen sobre el mismo contrato técnico, pero en tareas que puedan desarrollarse en paralelo.

OpenCode permite justamente esto mediante AGENTS.md, agentes especializados y comandos reutilizables; además, AGENTS.md puede versionarse en Git y compartirse entre ambos entornos.

1. Cómo arrancaría el proyecto

El flujo general sería:

                 GITHUB
                   │
                develop
                   │
         ┌─────────┴─────────┐
         │                   │
     Programador A       Programador B
     Backend/API         Flutter
         │                   │
     OpenCode A          OpenCode B
         │                   │
         └─────────┬─────────┘
                   │
                Pull Request
                   │
              Revisión de ambos
                   │
                 develop
                   │
                 main

No recomiendo que ambos trabajen directamente sobre develop.

Cada uno tendría su propia rama:

develop


feature/backend-base
feature/flutter-base

Después:

feature/backend-base
        ↓
Pull Request
        ↓
develop

y:

feature/flutter-base
        ↓
Pull Request
        ↓
develop
2. Pero antes de dividir el trabajo hay una etapa que deben hacer juntos

No empiecen uno con Django y el otro con Flutter inmediatamente.

Primero hagan juntos la "fundación" del proyecto.

Los dos deberían estar presentes mientras OpenCode prepara:

total-cuadreras/

y:

backend/
frontend/
docs/
.github/
AGENTS.md
opencode.json

También definiría juntos:

modelo de datos
estructura de carpetas
convenciones
nombres
API
autenticación
estrategia Git

Esto es crítico porque después las dos IAs van a trabajar sobre esos contratos.

3. El archivo más importante para OpenCode: AGENTS.md

OpenCode recomienda precisamente usar AGENTS.md para las instrucciones específicas del proyecto, y ese archivo debería estar versionado en Git para que ambos trabajen con las mismas reglas. /init puede generar una primera versión automáticamente.

Yo tendría:

total-cuadreras/
│
├── AGENTS.md
│
├── docs/
│   ├── arquitectura.md
│   ├── modelo-datos.md
│   ├── api.md
│   ├── frontend.md
│   ├── seguridad.md
│   └── desarrollo.md
│
├── backend/
│
├── frontend/
│
└── .opencode/

AGENTS.md sería prácticamente el manual operativo de las IAs.

Y dentro debería decir cosas como:

Este proyecto es Total Cuadreras 2.0.


Stack:
- Django
- DRF
- PostgreSQL
- Flutter
- Dart


Nunca cambiar de framework sin autorización.


Antes de modificar código:
1. leer arquitectura.md
2. leer modelo-datos.md
3. leer api.md cuando la tarea implique API
4. leer frontend.md cuando la tarea implique Flutter


No duplicar funcionalidades.
No cambiar modelos por iniciativa propia.
No modificar archivos fuera del alcance sin justificarlo.
Ejecutar tests después de cambios.
4. No dependería solamente de AGENTS.md

Haría algo todavía mejor.

OpenCode permite usar skills reutilizables mediante archivos SKILL.md y comandos personalizados dentro de .opencode/commands.

Por ejemplo:

.opencode/
├── commands/
│   ├── revisar.md
│   ├── test.md
│   ├── feature.md
│   └── review.md
│
└── skills/
    ├── backend/
    │   └── SKILL.md
    ├── flutter/
    │   └── SKILL.md
    ├── testing/
    │   └── SKILL.md
    └── database/
        └── SKILL.md

Así no tienen que pegar constantemente prompts gigantes.

5. Cómo trabajaría el Programador A

Yo asignaría inicialmente:

Programador A → Backend / Base de datos / API

Su responsabilidad principal:

Django
PostgreSQL
Modelos
Migraciones
Serializers
Views
Endpoints
JWT
Permisos
Moderación
Tests backend
Docker backend

Su primera rama podría ser:

feature/backend-foundation

Su OpenCode debe recibir tareas como:

Analiza /docs/arquitectura.md y /docs/modelo-datos.md. Implementa únicamente la base del backend. No desarrolles frontend. No agregues funcionalidades no definidas.

Luego dividiría el trabajo.

A1
Django + configuración
PostgreSQL
estructura apps
usuario
A2
geografia
lugares
A3
personas
caballos
studs
propietarios
cuidadores
jockeys
A4
eventos
carreras
participaciones
A5
videos
configuración
auditoría
A6
serializers
viewsets
routers
filtros
paginación
A7
JWT
roles
permisos
moderación
A8
tests
6. Cómo trabajaría el Programador B
Programador B → Flutter / UI / UX

Su rama:

feature/flutter-foundation

Responsabilidad:

Flutter
Dart
navegación
estado
modelos
servicios API
widgets
screens
responsive
Flutter Web
tests

Pero hay una particularidad:

no debería empezar haciendo pantallas reales que dependan de endpoints que todavía no existen.

Primero debería construir la arquitectura Flutter.

Por ejemplo:

frontend/lib/


core/
  constants/
  errors/
  network/
  utils/


data/
  models/
  repositories/
  services/


domain/
  entities/
  repositories/


application/
  providers/
  controllers/


presentation/
  screens/
  widgets/
  layouts/


routing/

Y después trabajar con datos mock mientras el backend todavía está avanzando.

7. Esto permite trabajar en paralelo

Por ejemplo:

Backend

OpenCode A:

Implementar:


GET /api/v1/caballos/
GET /api/v1/caballos/{id}/
GET /api/v1/caballos/{id}/historial/

Mientras tanto...

Flutter

OpenCode B:

Implementar:


HorseSearchPage
HorseListPage
HorseDetailPage

usando un repository abstracto y datos mock.

Después se conecta:

Flutter
   ↓
HorseRepository
   ↓
ApiService
   ↓
Django

No necesitan esperar uno al otro para cada funcionalidad.

8. Lo más importante: trabajar por FEATURES

No trabajaría de esta forma:

Programador A hace todo backend.
Programador B hace todo frontend.

durante meses.

Eso genera una integración gigante al final.

Trabajaría por features verticales.

Ejemplo:

FEATURE: CABALLOS

A:

modelo
API
tests

B:

modelo Flutter
repository
pantalla búsqueda
pantalla detalle
tests

Luego integran.

Después:

FEATURE: EVENTOS

A:

modelo
CRUD
moderación
API

B:

pantallas
formularios
detalle

Y así sucesivamente.

Esto es muchísimo mejor para dos personas.

9. Nuestro orden concreto sería

Yo arrancaría así:

Sprint 0

Ambos:

Repositorio
Git
Docker
AGENTS.md
docs
OpenCode
estructura inicial
Sprint 1

Programador A:

Django
PostgreSQL
usuarios
geografía
lugares

Programador B:

Flutter
routing
tema visual
arquitectura
network layer
manejo de estado
Sprint 2

A:

caballos
studs
propietarios
cuidadores
jockeys

B:

modelos Flutter
repositorios
búsqueda
perfil caballo
Sprint 3

A:

eventos
carreras
participaciones

B:

eventos
carreras
detalle
resultados
Sprint 4

A:

JWT
roles
permisos

B:

login
sesión
perfiles
restricción de funcionalidades
Sprint 5

A:

moderación
configuración
auditoría

B:

panel administrador
crear evento
moderar evento
10. Para ustedes hay un feature particularmente interesante

El de:

PERMITIR_CREACION_EVENTOS_USUARIOS

Lo implementaría como una feature completa.

Backend:

ConfiguracionSistema
        ↓
permitir_eventos_usuario

Flutter:

Configuración recibida
        ↓
mostrar "Crear evento"

Pero backend:

POST /api/v1/eventos/
        ↓
¿usuario autenticado?
        ↓
¿feature habilitada?
        ↓
¿tiene permiso?
        ↓
crear PENDIENTE

Así la IA de Flutter nunca puede "inventar" permisos.

11. Un detalle MUY importante con OpenCode

OpenCode tiene agentes especializados y un agente Plan pensado para analizar sin modificar el código; también permite configurar agentes adicionales y sus permisos.

Yo aprovecharía esto.

Cada uno debería tener al menos:

Plan
Build
Review

Y posiblemente:

Backend
Flutter

Por ejemplo:

Plan
 ↓
Analiza qué hacer


Build
 ↓
Implementa


Review
 ↓
Busca errores

Eso es mucho mejor que darle siempre a la IA permiso para modificar todo inmediatamente.

12. Incluso podemos tener agentes especializados

Por ejemplo:

@backend
@flutter
@database
@reviewer
@security

OpenCode permite agentes primarios y subagentes, y los subagentes pueden ser invocados explícitamente.

Entonces podrías decir:

@backend implementa el endpoint de carreras.

y luego:

@reviewer revisa la implementación.

Mientras tu compañero puede estar trabajando en Flutter.

13. También crearíamos comandos personalizados

OpenCode permite definir comandos reutilizables, por ejemplo /test, /review, /analyze, etc.

Yo crearía:

/analyze
/feature
/test
/review
/backend
/flutter
/security

Por ejemplo:

/review

podría hacer que OpenCode:

analice git diff
revise arquitectura
revise tests
revise errores
no modifique código

Y:

/test

ejecute:

backend tests
flutter tests

según lo que haya cambiado.

14. Una regla fundamental para los dos

Nunca hagan que las dos IAs modifiquen el mismo archivo simultáneamente.

Ejemplo peligroso:

Programador A
OpenCode
→ models.py


Programador B
OpenCode
→ models.py

al mismo tiempo.

Eso aumenta muchísimo las posibilidades de conflicto.

Mejor:

A → backend/apps/carreras/*
B → frontend/lib/features/carreras/*
15. Y cuando ambos necesiten cambiar una decisión central

Por ejemplo:

models.py
API
arquitectura
AGENTS.md
docker-compose.yml

Eso se coordina entre ustedes antes.

Regla:

CAMBIO ARQUITECTÓNICO
        ↓
hablan los dos
        ↓
actualizan documentación
        ↓
recién después OpenCode implementa

No dejen que una IA cambie la arquitectura de forma implícita.

16. Cómo debería ser una sesión real

Supongamos que mañana empezás vos.

Abrís:

cd total-cuadreras
opencode

OpenCode puede inicializar las reglas del proyecto mediante /init, que analiza el repositorio y genera AGENTS.md; después ese archivo se compromete a Git.

Después:

/init

Pero yo no confiaría ciegamente en el AGENTS.md generado.

Lo revisaríamos y lo adaptaríamos a nuestra arquitectura.

Luego:

Planificá la implementación de la Fase 1 del backend.
No modifiques código todavía.
Lee AGENTS.md y toda la documentación relacionada.

Revisamos el plan.

Después:

Implementa solamente la tarea 1.

La IA modifica.

Luego:

Ejecuta los tests correspondientes y revisa tu propia implementación.

Y finalmente:

git status
git diff
git add .
git commit
git push
17. Tu compañero haría exactamente lo mismo

Pero trabajando su área:

cd total-cuadreras
opencode

Y:

Lee AGENTS.md.


Planifica la arquitectura inicial de Flutter Web/Mobile.
No modifiques código todavía.

Después:

Implementa solamente la estructura base de Flutter.

Luego:

Ejecuta flutter analyze y tests.

Y commit.

18. Qué NO deberían hacer

No recomiendo esto:

"OpenCode, haceme todo Total Cuadreras."

Tampoco:

"Revisa todo el proyecto y corrige todo."

Y mucho menos:

"Implementa backend y frontend completo."

El problema no es que OpenCode no pueda escribir muchísimo código.

El problema es que ustedes pierden control sobre la arquitectura.

Para vibecoding profesional, la IA debe ser:

Arquitecto secundario
+
Implementador
+
Reviewer

pero ustedes siguen siendo:

responsables de arquitectura
+
responsables del producto
19. El sistema de trabajo que les recomiendo

En una feature:

                 FEATURE
                    │
             ┌──────┴──────┐
             │             │
           BACKEND       FLUTTER
             │             │
          OpenCode      OpenCode
             │             │
             └──────┬──────┘
                    │
                 GITHUB
                    │
               Pull Request
                    │
               REVIEW IA
                    │
              REVIEW HUMANO
                    │
                  MERGE

Y ambos hacen review del código del otro.

Eso es especialmente importante porque están usando IA.

20. La primera semana debería terminar así

No intentaría terminar "Total Cuadreras".

El objetivo sería tener:

✅ Git configurado
✅ develop
✅ main
✅ AGENTS.md
✅ documentación base
✅ OpenCode configurado
✅ Django funcionando
✅ PostgreSQL funcionando
✅ Flutter funcionando
✅ Flutter Web funcionando
✅ CI funcionando
✅ usuario base
✅ modelo geográfico
✅ arquitectura frontend lista

Entonces ya tendrían una plataforma sobre la cual empezar a construir features reales.

21. Y yo haría algo más antes de escribir el primer modelo

Con todo lo que ya definimos, el próximo paso práctico debería ser preparar el repositorio para ustedes dos y para OpenCode.

Es decir, crear exactamente:

total-cuadreras/
├── AGENTS.md
├── opencode.json
├── README.md
├── docs/
│   ├── arquitectura.md
│   ├── modelo-datos.md
│   ├── api.md
│   ├── frontend.md
│   ├── seguridad.md
│   ├── desarrollo.md
│   └── vibecoding.md
├── .opencode/
│   ├── commands/
│   └── skills/
├── backend/
├── frontend/
└── .github/

y además preparar los prompts/comandos que cada uno le va a dar a OpenCode para la primera sesión, de manera que ustedes puedan abrir dos terminales, ejecutar OpenCode y comenzar a construir en paralelo sin improvisar.

Ese sería el verdadero punto de partida del proyecto.

Si quieres, puedo:

Summarize the recommended parallel workflow with OpenCode for the project
Explain the role and importance of the AGENTS.md file in this project
Transform instructions into a detailed checklist for starting the project with OpenCode
Fuentes
NotebookLM