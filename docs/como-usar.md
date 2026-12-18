# Cómo usar el banco

## Claude Code

```
/plugin marketplace add AgusMuzi79/banco-claude
/plugin install banco-core@banco-claude
```

Actualizar después de que se mergean cambios:

```
/plugin marketplace update banco-claude
```

Para probar cambios locales antes de un PR, desde la raíz del repo clonado:

```
/plugin marketplace add ./
```

## claude.ai

1. `python3 scripts/empaquetar_skills.py`
2. Subí el `.zip` que necesites desde Configuración → Capacidades → Skills.

## Trabajar en el repo con Claude Code

Abrí Claude Code en la raíz. Lee `CLAUDE.md` solo y sigue la forma de trabajar: crea ramas, valida, arma el texto del PR.

Atajos útiles:

- `/nueva-skill <nombre> <destino>` para arrancar una skill.
- "Usá el agente revisor-skills para revisar mi rama" antes de abrir el PR.
