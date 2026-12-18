---
description: Arranca una skill nueva en el banco con la plantilla y las convenciones
argument-hint: <nombre-de-la-skill> [plugin|personal/<nombre>]
---

Creá una skill nueva en este repo usando la skill `crear-skill`.

Argumentos: $ARGUMENTS

- El primer argumento es el nombre de la skill (kebab-case).
- El segundo es el destino: un plugin existente en `plugins/` o `personal/<nombre>`. Si no viene, preguntá.

Seguí el flujo de `CLAUDE.md`: rama `skill/<nombre>`, copia de `templates/skill-ejemplo/`, description primero, validación con `python3 scripts/validar.py`, y al final el texto del PR.
