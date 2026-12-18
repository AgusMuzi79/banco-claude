#!/usr/bin/env python3
"""Genera un .zip por skill en dist/ para subir a claude.ai.

Uso:
    python3 scripts/empaquetar_skills.py              # todas las skills de plugins/
    python3 scripts/empaquetar_skills.py --personal   # incluye personal/
    python3 scripts/empaquetar_skills.py crear-skill  # solo las que se nombran
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIST = RAIZ / "dist"
IGNORAR = {"__pycache__", ".DS_Store"}


def encontrar_skills(incluir_personal: bool) -> list[Path]:
    bases = [RAIZ / "plugins"]
    if incluir_personal:
        bases.append(RAIZ / "personal")
    skills = []
    for base in bases:
        if base.is_dir():
            skills += [p.parent for p in base.rglob("SKILL.md")]
    return sorted(skills)


def empaquetar(carpeta: Path) -> Path:
    DIST.mkdir(exist_ok=True)
    destino = DIST / f"{carpeta.name}.zip"
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(carpeta.rglob("*")):
            if f.is_file() and not any(p in IGNORAR for p in f.parts):
                z.write(f, Path(carpeta.name) / f.relative_to(carpeta))
    return destino


def main() -> int:
    args = sys.argv[1:]
    incluir_personal = "--personal" in args
    nombres = {a for a in args if not a.startswith("--")}
    skills = encontrar_skills(incluir_personal)
    if nombres:
        skills = [s for s in skills if s.name in nombres]
    if not skills:
        print("No encontré skills para empaquetar.")
        return 1
    for s in skills:
        print(f"{s.relative_to(RAIZ)} -> {empaquetar(s).relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
