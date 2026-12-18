# Cómo aportar (versión corta)

La versión completa está en [`CLAUDE.md`](CLAUDE.md).

## Primera vez

1. Pedile a Agus que te sume como colaborador del repo.
2. Cloná: `git clone git@github.com:AgusMuzi79/banco-claude.git`
3. Creá tu carpeta: `personal/<tu-nombre>/` con un `README.md`.
4. Sumate a `.github/CODEOWNERS` para tu carpeta.
5. Instalá el hook anti-secretos (opcional pero recomendado):
   ```bash
   pip install pre-commit && pre-commit install
   ```

## Cada vez que aportás

```bash
git checkout main && git pull
git checkout -b skill/mi-skill          # o plugin/, docs/, fix/, chore/
# ... cambios ...
python3 scripts/validar.py
git commit -m "feat(plugin): descripción corta"
git push -u origin skill/mi-skill
# abrir PR en GitHub
```

## Prefijos de rama

| Prefijo | Para |
|---|---|
| `skill/` | skill nueva o cambio grande |
| `plugin/` | plugin nuevo |
| `docs/` | documentación, prompts, aprendizajes |
| `fix/` | arreglos |
| `chore/` | scripts, CI, estructura |

## Commits

Conventional Commits en español: `feat`, `fix`, `docs`, `chore`, `refactor`.
Ej: `feat(banco-core): agrega comando /nueva-skill`

## Prohibido

- Push directo a `main`.
- Secretos, `.env`, tokens, datos de clientes o personales.
- Tocar la carpeta `personal/` de otro sin avisar.
