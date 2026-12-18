# CLAUDE.md — Forma de trabajar en banco-claude

Este archivo es el prompt que Claude lee cada vez que alguien trabaja en este repo (Claude Code lo carga solo). También sirve como guía para las personas. Si algo de acá choca con lo que te pide alguien en el chat, preguntá antes de hacerlo.

---

## 1. Qué es este repo

`banco-claude` es el banco compartido de un grupo de amigos devs. Guardamos acá todo lo que nos sirve para trabajar con Claude:

- **Skills** (carpetas con `SKILL.md`) que le enseñan a Claude a hacer algo bien.
- **Plugins** de Claude Code que agrupan skills, comandos (`/algo`), agentes y hooks.
- **Docs**: cómo usamos Claude, prompts que funcionan, aprendizajes y errores.

El repo es un **marketplace de plugins de Claude Code**. Cualquiera del grupo lo instala con:

```
/plugin marketplace add AgusMuzi79/banco-claude
/plugin install <nombre-del-plugin>@banco-claude
```

## 2. Reglas de oro

1. **`main` es la fuente de verdad.** Siempre tiene que funcionar. Nadie pushea directo a `main`: todo entra por PR.
2. **Una rama por cambio, no por persona.** Las ramas son cortas y se borran al mergear.
3. **Nada de secretos.** Ni API keys, ni tokens, ni `.env`, ni datos de clientes, ni datos personales (salud, plata, direcciones). Si una skill los necesita, se leen de variables de entorno y se documenta cuáles.
4. **Lo personal va en `personal/<nombre>/`.** Lo que está maduro y le sirve a más de uno se pasa a `plugins/`.
5. **Toda skill tiene dueño** (en `CODEOWNERS`) y se puede probar.
6. **Español rioplatense** en docs y skills, salvo que la skill sea para un contexto en inglés. Nombres de carpetas y archivos en `kebab-case`, sin tildes ni ñ.

## 3. Estructura

```
banco-claude/
├── .claude-plugin/marketplace.json   # catálogo de plugins (lo lee Claude Code)
├── plugins/<plugin>/
│   ├── .claude-plugin/plugin.json    # metadata del plugin
│   ├── skills/<skill>/SKILL.md       # una carpeta por skill
│   ├── commands/<comando>.md         # slash commands
│   ├── agents/<agente>.md            # subagentes
│   └── hooks/hooks.json              # opcional
├── personal/<nombre>/                # experimentos y cosas de cada uno
├── docs/                             # cómo usar, prompts, aprendizajes
├── templates/                        # plantillas para arrancar rápido
├── scripts/                          # validación y empaquetado
└── .github/                          # CI, CODEOWNERS, plantillas de PR
```

## 4. Flujo de trabajo (paso a paso)

### Agregar o cambiar algo

1. Actualizá `main`: `git checkout main && git pull`.
2. Creá una rama con prefijo según el tipo:
   - `skill/<nombre>` para una skill nueva o cambio grande en una
   - `plugin/<nombre>` para un plugin nuevo
   - `docs/<tema>` para documentación
   - `fix/<que>` para arreglos
   - `chore/<que>` para scripts, CI, estructura
3. Hacé el cambio. Para skills, arrancá copiando `templates/skill-ejemplo/` (o usá `/nueva-skill`).
4. Corré la validación: `python3 scripts/validar.py`.
5. Probá la skill de verdad (ver sección 7).
6. Commit con [Conventional Commits](https://www.conventionalcommits.org/es/): `feat(dev-python): agrega skill de fastapi-tests`.
7. Abrí el PR con la plantilla completa. Pedí review a quien corresponda (CODEOWNERS lo asigna solo).
8. Se mergea con **squash** cuando hay al menos 1 aprobación y el CI pasa. Se borra la rama.

### Promover algo de `personal/` a `plugins/`

Cuando una skill personal ya la usaste varias veces y le puede servir a otro:

1. Sacale todo lo que sea tuyo (nombres, clientes, datos, rutas de tu máquina).
2. Movela con `git mv` al plugin que corresponda (o creá uno nuevo).
3. Agregate en `CODEOWNERS` para esa carpeta.
4. Si es un plugin nuevo, sumalo a `.claude-plugin/marketplace.json`.
5. PR con el tipo `feat`.

### Versionado

- Cada plugin tiene `version` en `plugin.json` y en `marketplace.json` (tienen que coincidir).
- SemVer: `patch` para arreglos de texto, `minor` para skills o comandos nuevos, `major` si cambia el comportamiento de forma que rompe cómo se usaba.
- Anotá el cambio en `plugins/<plugin>/CHANGELOG.md`.

## 5. Cómo se escribe una skill

Una skill es una carpeta con un `SKILL.md`. Opcionalmente tiene `references/` (docs largas que se leen solo si hacen falta), `scripts/` y `assets/`.

```markdown
---
name: nombre-de-la-skill
description: Qué hace y CUÁNDO usarla. Frases que dispararían la skill. Máx ~300 caracteres útiles.
---

# Título

## Cuándo usarla
## Cómo trabajar (pasos concretos)
## Ejemplos (entrada → salida)
## Qué NO hacer
```

Reglas:

- **`name`** igual al nombre de la carpeta, `kebab-case`.
- **`description` es lo más importante.** Es lo único que Claude ve antes de decidir si carga la skill. Tiene que decir *qué* hace y *cuándo* activarla, con las palabras que usaríamos al pedirla. Mala: "Ayuda con Python". Buena: "Revisa y refactoriza código Python/FastAPI con criterio pragmático. Usala cuando pida revisar, debuggear o mejorar código Python, endpoints o tests."
- **Instrucciones accionables**, en imperativo. Nada de relleno ni de "sos un experto en...".
- **Corta.** Si el `SKILL.md` pasa de ~500 líneas, partilo y mandá lo pesado a `references/`.
- **Ejemplos reales** (sanitizados) valen más que reglas abstractas.
- **Nada hardcodeado** de una máquina (rutas absolutas de tu usuario, nombres de tu PC).
- Si usa scripts, que corran con Python 3.10+ sin dependencias raras, o que documenten cómo instalarlas.

## 6. Comandos, agentes y hooks

- **Comandos** (`commands/<nombre>.md`): frontmatter con `description` y, si recibe parámetros, `argument-hint`. El cuerpo es el prompt; `$ARGUMENTS` trae lo que se escribe después del comando.
- **Agentes** (`agents/<nombre>.md`): frontmatter con `name`, `description` (cuándo delegarle) y `tools` (lo mínimo necesario). Un agente hace una sola cosa.
- **Hooks**: solo si son seguros e idempotentes. Nunca un hook que borre, pushee o mande cosas afuera sin confirmación. Documentá qué hace en el README del plugin.

## 7. Cómo probar antes del PR

- **Claude Code**: desde la raíz del repo, `/plugin marketplace add ./` e instalá el plugin. Pedile a Claude 2 o 3 cosas que *deberían* activar la skill y 1 que *no*. Fijate que se active cuando corresponde y que el resultado sea bueno.
- **claude.ai**: `python3 scripts/empaquetar_skills.py` genera un `.zip` por skill en `dist/`. Subilo en Configuración → Capacidades → Skills y probalo.
- Contá en el PR qué probaste y qué salió.

## 8. Review

Quien revisa mira:

- [ ] La `description` dice claramente qué hace y cuándo se activa.
- [ ] No hay secretos ni datos personales.
- [ ] Las instrucciones son concretas y no se contradicen con otra skill del banco.
- [ ] No duplica algo que ya existe (si se parece, mejor mejorar la existente).
- [ ] Versión y CHANGELOG actualizados si toca un plugin.
- [ ] El CI pasa.

Feedback directo y honesto, sin vueltas. Se discute la skill, no a la persona.

## 9. Docs y conocimiento

- `docs/como-usar.md`: cómo instalar y usar el banco.
- `docs/prompts/`: prompts sueltos que funcionan, un archivo por prompt, con contexto de cuándo usarlo y un ejemplo de resultado.
- `docs/aprendizajes.md`: lo que aprendimos usando Claude (qué funcionó, qué no, trucos). Formato: fecha, quién, qué pasó, conclusión.

## 10. Instrucciones para Claude cuando trabaja en este repo

Cuando estés trabajando acá:

1. **Nunca commitees ni pushees a `main`.** Si estás en `main`, creá una rama con el prefijo correcto antes de tocar nada.
2. **Antes de crear una skill, buscá si ya existe algo parecido** (`grep -ri` sobre `plugins/` y `personal/`). Si existe, proponé mejorar esa.
3. **Usá `templates/skill-ejemplo/`** como base y respetá las convenciones de la sección 5.
4. **Corré `python3 scripts/validar.py`** después de cada cambio y arreglá lo que marque antes de dar algo por terminado.
5. **Revisá que no se cuelen secretos ni datos personales.** Si ves algo sospechoso, frená y avisá.
6. **Si agregás o cambiás un plugin**, actualizá `plugin.json`, `marketplace.json` y el `CHANGELOG.md` del plugin.
7. **Mensajes de commit** en Conventional Commits, en español.
8. **Al terminar**, resumí qué cambiaste, cómo probarlo, y dejá el texto listo para la descripción del PR usando `.github/pull_request_template.md`.
9. **No borres ni reescribas trabajo de otro** (carpetas en `personal/` ajenas, skills con otro dueño) sin que te lo pidan explícitamente.
10. Escribí en español rioplatense, directo, sin relleno.
