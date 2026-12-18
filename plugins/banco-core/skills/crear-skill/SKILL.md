---
name: crear-skill
description: Crea o mejora skills para el repo banco-claude siguiendo sus convenciones. Usala cuando pidan crear una skill, armar una skill nueva, pasar un prompt a skill, mejorar la description de una skill o promover una skill de personal/ a un plugin.
---

# Crear skills para banco-claude

## Cuándo usarla

- "Haceme una skill para X"
- "Pasá este prompt a una skill"
- "Mejorá la description de esta skill, no se activa"
- "Movamos esta skill de personal a un plugin"

## Cómo trabajar

1. **Entendé el caso de uso.** Preguntá solo lo que falte de esto:
   - Qué tarea resuelve y con qué entrada.
   - Qué frases usaría alguien para pedirla.
   - Un ejemplo de resultado bueno.
   - Si es personal (`personal/<nombre>/`) o compartida (`plugins/<plugin>/skills/`).
2. **Buscá duplicados**: `grep -ril "<palabra clave>" plugins personal`. Si hay algo parecido, proponé mejorar esa skill.
3. **Creá la rama** si estás en `main`: `git checkout -b skill/<nombre>`.
4. **Copiá la plantilla**: `cp -r templates/skill-ejemplo <destino>/<nombre>` y renombrá.
5. **Escribí la `description` primero.** Qué hace + cuándo usarla + frases disparadoras. Sin "sos un experto".
6. **Escribí el cuerpo** en imperativo: cuándo usarla, pasos, ejemplos, qué no hacer. Menos de ~500 líneas; lo pesado va a `references/`.
7. **Si va a un plugin**: subí la versión en `plugin.json` y `marketplace.json` y anotá en el `CHANGELOG.md` del plugin.
8. **Validá**: `python3 scripts/validar.py`.
9. **Cerrá** con un resumen, cómo probarla (2-3 pedidos que deberían activarla, 1 que no) y el texto del PR.

## Ejemplo de description

Mala:
> Ayuda con tests.

Buena:
> Escribe tests de pytest para endpoints FastAPI con fixtures de base de datos. Usala cuando pida tests, cobertura, testear un endpoint o armar fixtures.

## Qué NO hacer

- Meter secretos, rutas de una máquina o datos de clientes.
- Crear una skill que haga cinco cosas distintas: mejor cinco skills.
- Pushear a `main`.
