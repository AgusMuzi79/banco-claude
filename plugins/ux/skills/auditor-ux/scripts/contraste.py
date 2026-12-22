#!/usr/bin/env python3
"""
Calcula el ratio de contraste WCAG 2.2 entre dos colores y reporta qué niveles cumple.

Uso:
    python contraste.py "#8A8A8A" "#F0F0F0"
    python contraste.py "rgb(138,138,138)" white
    python contraste.py "#333" "#fff" --size 20 --bold

Con --size (en px) indica si el texto califica como "grande" (>= 24px normal, o
>= 18.66px bold), que baja el umbral AA de 4.5:1 a 3:1.

Sin argumentos, corre una batería de ejemplos de referencia.
"""

import re
import sys

NAMED = {
    "white": (255, 255, 255), "black": (0, 0, 0), "red": (255, 0, 0),
    "green": (0, 128, 0), "blue": (0, 0, 255), "gray": (128, 128, 128),
    "grey": (128, 128, 128), "silver": (192, 192, 192), "yellow": (255, 255, 0),
    "orange": (255, 165, 0), "purple": (128, 0, 128), "navy": (0, 0, 128),
}


def parse_color(s):
    """Acepta #rgb, #rrggbb, rgb(r,g,b), rgba(...), o un nombre CSS básico."""
    s = s.strip().lower()

    if s in NAMED:
        return NAMED[s]

    m = re.match(r"rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)", s)
    if m:
        return tuple(int(round(float(g))) for g in m.groups())

    h = s.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) == 8:  # #rrggbbaa -> se ignora el alpha
        h = h[:6]
    if len(h) != 6 or not re.fullmatch(r"[0-9a-f]{6}", h):
        raise ValueError(f"No pude interpretar el color: {s!r}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def relative_luminance(rgb):
    """Luminancia relativa segun la definicion de WCAG 2.x."""
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(c1, c2):
    l1, l2 = relative_luminance(c1), relative_luminance(c2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def is_large_text(size_px, bold):
    """WCAG: 18pt = 24px normal, 14pt bold = 18.66px bold."""
    if size_px is None:
        return False
    return size_px >= 18.66 if bold else size_px >= 24


def report(fg, bg, size_px=None, bold=False):
    c1, c2 = parse_color(fg), parse_color(bg)
    ratio = contrast_ratio(c1, c2)
    large = is_large_text(size_px, bold)

    def hexof(rgb):
        return "#{:02X}{:02X}{:02X}".format(*rgb)

    print(f"\n  {hexof(c1)} sobre {hexof(c2)}")
    if size_px:
        kind = "grande" if large else "normal"
        print(f"  Texto de {size_px}px{' bold' if bold else ''} -> cuenta como texto {kind}")
    print(f"  Ratio de contraste: {ratio:.2f}:1\n")

    text_aa = 3.0 if large else 4.5
    text_aaa = 4.5 if large else 7.0

    checks = [
        (f"Texto AA (SC 1.4.3)", text_aa),
        (f"Texto AAA (SC 1.4.6)", text_aaa),
        ("Componentes UI / iconos / foco (SC 1.4.11, 2.4.11)", 3.0),
    ]

    for label, threshold in checks:
        ok = ratio >= threshold
        mark = "PASA" if ok else "FALLA"
        gap = "" if ok else f"  (faltan {threshold - ratio:.2f} puntos)"
        print(f"  [{mark:5}] {label} — minimo {threshold}:1{gap}")

    print()
    if ratio < 3.0:
        print("  Veredicto: no cumple ningun umbral. S3 como minimo, S4 si es texto esencial.")
    elif ratio < text_aa:
        print("  Veredicto: sirve para componentes UI, NO para este texto. Violacion AA -> S3.")
    else:
        print("  Veredicto: cumple AA para este uso.")
    print()
    return ratio


def demo():
    print("Ejemplos de referencia (sin argumentos):")
    cases = [
        ("#8A8A8A", "#FFFFFF", 16, False),   # gris tipico sobre blanco
        ("#8A8A8A", "#2563EB", 16, False),   # gris sobre color de marca
        ("#767676", "#FFFFFF", 16, False),   # el gris mas claro que pasa AA
        ("#FFFFFF", "#2563EB", 16, False),   # blanco sobre azul
    ]
    for fg, bg, size, bold in cases:
        report(fg, bg, size, bold)


def main():
    args = [a for a in sys.argv[1:]]
    if not args:
        demo()
        return

    bold = "--bold" in args
    args = [a for a in args if a != "--bold"]

    size = None
    if "--size" in args:
        i = args.index("--size")
        try:
            size = float(args[i + 1])
        except (IndexError, ValueError):
            print("--size necesita un numero en px")
            sys.exit(1)
        del args[i:i + 2]

    if len(args) != 2:
        print(__doc__)
        sys.exit(1)

    try:
        report(args[0], args[1], size, bold)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
