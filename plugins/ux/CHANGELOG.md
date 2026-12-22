# Changelog — ux

## 0.1.2 — 2026-12-22

- `references/accesibilidad.md`: corrige los criterios de foco de WCAG 2.2. El contraste del indicador es SC 1.4.11 (AA); SC 2.4.11 es "Focus Not Obscured (Minimum)" (AA) y "Focus Appearance" es SC 2.4.13 (AAA).

## 0.1.1 — 2026-12-22

- `contraste.py`: valida rango 0-255 y alpha, rechaza texto sobrante, mezcla el frente translúcido sobre el fondo (antes descartaba el alpha) y rechaza fondos translúcidos.
- `contraste.py`: el ratio se muestra truncado y lo que falta redondeado hacia arriba, para que un FALLA nunca se lea "4.50:1, faltan 0.00".
- `contraste.py`: el chequeo de foco cita solo SC 1.4.11 (2.4.11 es "Focus Not Obscured").
- Tests en `scripts/test_contraste.py`.

## 0.1.0 — 2026-12-22

- Skill `auditor-ux` (con referencias y script `contraste.py`).
