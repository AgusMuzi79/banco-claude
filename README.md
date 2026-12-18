# banco-claude

Banco compartido de skills, plugins, prompts y aprendizajes para trabajar con Claude.

## Instalar (Claude Code)

```
/plugin marketplace add AgusMuzi79/banco-claude
/plugin install banco-core@banco-claude
```

Para ver todos los plugins disponibles: `/plugin` → pestaña del marketplace `banco-claude`.

## Usar las skills en claude.ai

```bash
python3 scripts/empaquetar_skills.py
```

Genera un `.zip` por skill en `dist/`. Se suben en claude.ai desde Configuración → Capacidades → Skills.

## Plugins

| Plugin | Qué trae | Dueño |
|---|---|---|
| `banco-core` | Skill para crear skills con las convenciones del banco, comando `/nueva-skill`, agente revisor de skills | @AgusMuzi79 |

## Cómo aportar

Leé [`CLAUDE.md`](CLAUDE.md) (forma de trabajar completa) y [`CONTRIBUTING.md`](CONTRIBUTING.md) (resumen rápido).

Resumen: rama corta desde `main` → cambio → `python3 scripts/validar.py` → PR → 1 aprobación → squash merge.

## Estructura

```
.claude-plugin/marketplace.json   catálogo de plugins
plugins/                          plugins compartidos (skills, comandos, agentes)
personal/<nombre>/                experimentos de cada uno
docs/                             cómo usar, prompts, aprendizajes
templates/                        plantillas
scripts/                          validación y empaquetado
```
