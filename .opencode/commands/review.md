---
description: Revisa el trabajo reciente (git diff + arquitectura + tests). No modifica código.
agent: reviewer
---

Revisá la implementación reciente como un reviewer estricto.

1. Leé `AGENTS.md` y la documentación relevante (`docs/`).
2. Ejecutá `git diff` (y `git diff --cached`) y analizá los cambios.
3. Revisá:
   - consistencia con la arquitectura y convenciones del proyecto;
   - seguridad (nunca confiar en el frontend, validación en backend, feature flags);
   - tests: ¿cubren el comportamiento nuevo? ¿pasan?
   - errores evidentes, duplicación, sobreingeniería.
4. Reportá hallazgos por severidad (crítica / alta / media / baja) con archivo:línea.

No modifiques código. Devolvé un informe claro.

$ARGUMENTS