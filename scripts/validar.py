#!/usr/bin/env python3
"""Valida skills, plugins y el marketplace de banco-claude. Sin dependencias externas."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_LINEAS_SKILL = 500
MIN_DESC = 40
MAX_DESC = 1024

PATRONES_SECRETOS = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{10,}"), "API key de Anthropic"),
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "API key tipo sk-"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "token de GitHub"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "access key de AWS"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "clave privada"),
    (re.compile(r"(?i)(password|passwd|secret|api_key|apikey)\s*[:=]\s*['\"][^'\"]{6,}['\"]"), "credencial hardcodeada"),
]
PATRONES_RUTAS = [
    (re.compile(r"[A-Z]:\\Users\\"), "ruta de Windows de una máquina"),
    (re.compile(r"/home/[a-z][a-z0-9_-]+/"), "ruta /home de una máquina"),
    (re.compile(r"/Users/[A-Za-z][A-Za-z0-9_-]+/"), "ruta /Users de una máquina"),
]

errores: list[str] = []
avisos: list[str] = []


def rel(p: Path) -> str:
    return str(p.relative_to(RAIZ))


def leer_frontmatter(path: Path) -> dict[str, str] | None:
    texto = path.read_text(encoding="utf-8")
    if not texto.startswith("---"):
        return None
    partes = texto.split("---", 2)
    if len(partes) < 3:
        return None
    datos: dict[str, str] = {}
    for linea in partes[1].strip().splitlines():
        if ":" in linea and not linea.startswith((" ", "\t", "-")):
            k, v = linea.split(":", 1)
            datos[k.strip()] = v.strip().strip("'\"")
    return datos


def validar_skill(carpeta: Path, es_plantilla: bool = False) -> None:
    skill_md = carpeta / "SKILL.md"
    if not skill_md.exists():
        errores.append(f"{rel(carpeta)}: falta SKILL.md")
        return
    fm = leer_frontmatter(skill_md)
    if fm is None:
        errores.append(f"{rel(skill_md)}: falta el frontmatter (--- name/description ---)")
        return
    nombre = fm.get("name", "")
    desc = fm.get("description", "")
    if not nombre:
        errores.append(f"{rel(skill_md)}: falta 'name'")
    elif not KEBAB.match(nombre):
        errores.append(f"{rel(skill_md)}: 'name' tiene que ser kebab-case ({nombre})")
    elif nombre != carpeta.name and not es_plantilla:
        errores.append(f"{rel(skill_md)}: 'name' ({nombre}) no coincide con la carpeta ({carpeta.name})")
    if not desc:
        errores.append(f"{rel(skill_md)}: falta 'description'")
    elif not es_plantilla:
        if len(desc) < MIN_DESC:
            errores.append(f"{rel(skill_md)}: 'description' muy corta, tiene que decir qué hace y cuándo usarla")
        if len(desc) > MAX_DESC:
            errores.append(f"{rel(skill_md)}: 'description' supera {MAX_DESC} caracteres")
        if not re.search(r"(?i)\b(usala|usar|cuando|use when|when)\b", desc):
            avisos.append(f"{rel(skill_md)}: la 'description' no dice CUÁNDO usarla")
    lineas = len(skill_md.read_text(encoding="utf-8").splitlines())
    if lineas > MAX_LINEAS_SKILL:
        avisos.append(f"{rel(skill_md)}: {lineas} líneas; pasá lo pesado a references/")


def validar_plugin(carpeta: Path) -> dict | None:
    manifest = carpeta / ".claude-plugin" / "plugin.json"
    if not manifest.exists():
        errores.append(f"{rel(carpeta)}: falta .claude-plugin/plugin.json")
        return None
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        errores.append(f"{rel(manifest)}: JSON inválido ({e})")
        return None
    for campo in ("name", "description", "version"):
        if not data.get(campo):
            errores.append(f"{rel(manifest)}: falta '{campo}'")
    if data.get("name") and data["name"] != carpeta.name:
        errores.append(f"{rel(manifest)}: 'name' ({data['name']}) no coincide con la carpeta ({carpeta.name})")
    if not (carpeta / "CHANGELOG.md").exists():
        avisos.append(f"{rel(carpeta)}: falta CHANGELOG.md")
    skills_dir = carpeta / "skills"
    if skills_dir.is_dir():
        for s in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            validar_skill(s)
    for tipo, campos in (("commands", ("description",)), ("agents", ("name", "description"))):
        d = carpeta / tipo
        if d.is_dir():
            for md in sorted(d.glob("*.md")):
                fm = leer_frontmatter(md)
                if fm is None:
                    errores.append(f"{rel(md)}: falta frontmatter")
                    continue
                for c in campos:
                    if not fm.get(c):
                        errores.append(f"{rel(md)}: falta '{c}'")
    return data


def validar_marketplace(plugins: dict[str, dict]) -> None:
    mp = RAIZ / ".claude-plugin" / "marketplace.json"
    if not mp.exists():
        errores.append("falta .claude-plugin/marketplace.json")
        return
    try:
        data = json.loads(mp.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        errores.append(f"marketplace.json: JSON inválido ({e})")
        return
    listados = {}
    for p in data.get("plugins", []):
        nombre = p.get("name")
        listados[nombre] = p
        src = p.get("source", "")
        if isinstance(src, str) and src.startswith("./"):
            if not (RAIZ / src).is_dir():
                errores.append(f"marketplace.json: '{nombre}' apunta a {src} que no existe")
        if nombre in plugins and p.get("version") != plugins[nombre].get("version"):
            errores.append(
                f"marketplace.json: versión de '{nombre}' ({p.get('version')}) "
                f"distinta a plugin.json ({plugins[nombre].get('version')})"
            )
    for nombre in plugins:
        if nombre not in listados:
            errores.append(f"plugin '{nombre}' no está en marketplace.json")


def buscar_secretos() -> None:
    ignorar = {".git", "dist", "__pycache__", "node_modules"}
    for f in RAIZ.rglob("*"):
        if not f.is_file() or any(parte in ignorar for parte in f.parts):
            continue
        if f.name == "validar.py" or f.suffix in {".png", ".jpg", ".zip", ".pdf"}:
            continue
        try:
            texto = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for patron, que in PATRONES_SECRETOS:
            if patron.search(texto):
                errores.append(f"{rel(f)}: posible {que}")
        if f.suffix == ".md" and "personal" not in f.parts:
            for patron, que in PATRONES_RUTAS:
                if patron.search(texto):
                    avisos.append(f"{rel(f)}: {que}")
        if f.name.startswith(".env") and f.name != ".env.example":
            errores.append(f"{rel(f)}: archivo .env commiteado")


def main() -> int:
    plugins: dict[str, dict] = {}
    plugins_dir = RAIZ / "plugins"
    if plugins_dir.is_dir():
        for p in sorted(x for x in plugins_dir.iterdir() if x.is_dir()):
            data = validar_plugin(p)
            if data:
                plugins[data.get("name", p.name)] = data
    validar_marketplace(plugins)

    personal = RAIZ / "personal"
    if personal.is_dir():
        for skill_md in personal.rglob("SKILL.md"):
            validar_skill(skill_md.parent)

    plantilla = RAIZ / "templates" / "skill-ejemplo"
    if plantilla.is_dir():
        validar_skill(plantilla, es_plantilla=True)

    buscar_secretos()

    for a in avisos:
        print(f"AVISO  {a}")
    for e in errores:
        print(f"ERROR  {e}")
    if errores:
        print(f"\n{len(errores)} error(es), {len(avisos)} aviso(s).")
        return 1
    print(f"OK — {len(plugins)} plugin(s) validado(s), {len(avisos)} aviso(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
